# Scheduled automations and daily briefs

## What It Is For

The Scheduled automations and daily briefs feature lets owners run recurring work and receive the results in chat. Owners can create, edit, preview, run, and delete recurring automation rules, and each run posts its results into a chat thread. Each rule keeps a current version that can be changed, along with an append-only history of earlier revisions. [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) Owners can back out of a deletion, which leaves the rule unchanged. [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) Daily briefs are controlled by a brief schedule, which owners can read and save through dedicated endpoints. Brief schedules have a minimum interval of two minutes, and the hour setting is bounded to a permitted range. [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) External clients can read a workspace's daily brief schedule once the request's input and ownership checks pass. [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) An automation definition must contain at least one action, and its conditions are limited in length. [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278) [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277) Extra instructions are capped at 500 characters. [automations/scheduled-task-model.ts:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-task-model.ts#L163-L163) Include and exclude lists for sites are capped in size. [automations/topic-watch-editor.tsx:254-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/topic-watch-editor.tsx#L254-L254) Invalid cron timing or webhook alias input is refused with a specific error so owners can correct it. [automations/rule-editor.tsx:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L89-L89) [automations/rule-editor.tsx:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L90-L90)

## Who Uses It

- browser.owner_principal
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-AUTO-15 | Read daily brief schedule | command | External client [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) |
| UC-AUTO-08 | Retrieve an MCP connection | command | External client [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) |
| UC-AUTO-01 | [Cancel an agent browser job](fn-uc--UC-AUTO-01) | command | External client [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230) |
| UC-AUTO-07 | Check the draft of an MCP connection | command | External client [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) |
| UC-AUTO-18 | Update the daily brief schedule | command | External client [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) |
| UC-AUTO-04 | [Cancel deleting an automation rule](fn-uc--UC-AUTO-04) | command | Any authenticated user [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-05 | [Delete automation rule](fn-uc--UC-AUTO-05) | command | Any authenticated user [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-06 | [Delete automation rule](fn-uc--UC-AUTO-06) | command | Any authenticated user [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-09 | [Save Automation Rule Version](fn-uc--UC-AUTO-09) | command | Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-10 | [Save topic watch rule](fn-uc--UC-AUTO-10) | command | Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-11 | [Edit automation settings](fn-uc--UC-AUTO-11) | command | Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-12 | [Move automation rule down](fn-uc--UC-AUTO-12) | command | Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-02 | [Create a blank scheduled task](fn-uc--UC-AUTO-02) | command | Any authenticated user [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUTO-03 | [Add condition to automation rule](fn-uc--UC-AUTO-03) | command | Any authenticated user [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUTO-13 | Preview automation rule | command | Any authenticated user [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUTO-14 | Create a blank scheduled task | command | Any authenticated user [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUTO-16 | Run history | command | Any authenticated user [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUTO-17 | Run history | command | Any authenticated user [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUTO-19 | View/Search Automation | query | Any authenticated user [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) |
| UC-AUTO-20 | get capabilities | query | Any authenticated user [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149) |
| UC-AUTO-22 | View/Search Automation | query | Any authenticated user [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144) |
| UC-AUTO-21 | View/Search Automation | query | Any authenticated user [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213) |

### UC-AUTO-15: Read daily brief schedule

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-15 [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
- Goal: Let an external client read a workspace's daily brief schedule after the request's input and ownership checks pass. [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
- Actors: External client [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
- Trigger: GET /api/v1/briefs/schedule [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
- Confidence: inferred [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:901-901](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L901-L901)

#### Main Flow

1. An external client sends a request to read the daily brief schedule. [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
2. The system validates the schedule input: the hour must be within its allowed value limit, and the timezone must be a valid IANA timezone of at least 1 and at most 100 characters, with the stricter limit of 64 characters also applied. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125)
3. The system checks that the request is well formed. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)
4. The system checks that a valid workspace identifier is provided. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
5. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
6. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)

#### Alternative and Exception Flows

- If Time zone is invalid, the system shows "Timezone must be a valid IANA timezone". [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- Internal checks: BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-828, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-AUTO-07: Brief Schedule hour has a value limit [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/models.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L408-L408)
- BR-AUTO-17: Brief Schedule timezone must pass its custom check [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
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
- BR-GEN-635: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-637: Time zone must be at least 1 characters long [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-42: Source time zone must be at most 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)



### UC-AUTO-08: Retrieve an MCP connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-08 [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)
- Goal: Return the details of one MCP connection to an external client when the request is valid and the connection exists. [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)
- Actors: External client [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)
- Trigger: GET /api/v1/mcp/connections/{connection_id} [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)
- Confidence: inferred [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)

#### Main Flow

1. The external client requests one MCP connection by its connection ID. [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)
2. The system validates that the connection ID matches the required format and that the terms version matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
3. The system checks that the workspace ID is valid, and it rejects the request with "A valid workspace ID is required" when the check fails. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
5. The system checks the incoming request. [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
6. The system looks up the MCP connection, and it returns "MCP connection not found" when no connection matches the connection ID. [tools/mcp_management_routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L164-L165)

#### Alternative and Exception Flows

- The request is refused with "A valid workspace ID is required" when the workspace ID is not in a valid format. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The request is refused with "A positive actor ID is required" when the actor ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The request is refused with "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The request is refused with "Source identity and generation must be supplied together" when only one of the source identity or the source generation is provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The request is refused with "A valid source ID and positive generation are required" when the source ID is invalid or the source generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The request is refused with "A positive actor ID is required" when the user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The request is refused with "MCP connection not found" when the connection lookup finds no matching MCP connection. [tools/mcp_management_routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L164-L165)
- Internal checks: BR-GEN-1087, BR-GEN-1564, BR-GEN-1568, BR-GEN-2254, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-AUT-188: The condition of this rule could not be worded in business terms. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-AUTO-43: Rejected with "MCP connection not found" (condition: test get connection select carries workspace and owner raises McpNotFound) [tools/mcp_management_routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L164-L165)
- BR-CONN-70: The condition of this rule could not be worded in business terms. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3601: The condition of this rule could not be worded in business terms. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-3711: Mcp connection timeout seconds has a value limit [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
- BR-GEN-626: Row terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-04: Row citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-150: The condition of this rule could not be worded in business terms. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-349: The condition of this rule could not be worded in business terms. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)



### UC-AUTO-07: Check the draft of an MCP connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-07 [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
- Goal: Give an external client a draft check result for an MCP connection in a workspace, or a clear refusal when the request or connection state is not valid. [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
- Actors: External client [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
- Trigger: POST /api/v1/mcp/connections/{connection_id}/draft-check [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
- Confidence: inferred [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)

> Note: +25 more in the rule catalogue [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
> Note: flow may be incomplete [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)

#### Main Flow

1. The external client requests a draft check for an MCP connection. [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
2. The system validates the request input against the required formats, lengths, and presence rules. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284)
3. The system checks that a valid workspace ID is provided. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
5. The system calculates the draft check result. [tools/mcp_stdio.py:518-522](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L518-L522)
6. The system checks whether the MCP connection changed during the draft check and returns a conflict if it did. [tools/mcp_management_routes.py:273-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L273-L276)

#### Alternative and Exception Flows

- The request fails with "A valid workspace ID is required" because the workspace ID is not a valid UUID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The request fails with "A positive actor ID is required" because the actor ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The request fails with "A positive membership revision is required" because the membership revision is not a positive whole number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The request fails with "Source identity and generation must be supplied together" because only one of the two was provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The request fails with "A valid source ID and positive generation are required" because the source ID or generation is invalid. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The request fails with "A positive actor ID is required" because the user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The request fails with "MCP connection loader returned a mismatched record" because the loaded connection does not match the requested connection ID. [tools/mcp_client.py:222-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L222-L223)
- The request fails with "MCP stdio cannot use bearer credentials" because a stdio connection was supplied with an authentication method other than none or with a bearer token. [tools/mcp_client.py:224-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L224-L227)
- The request fails with "MCP deployment profile transport is not assigned" because the connection transport is not streamable HTTP or the endpoint is missing. [tools/mcp_client.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L105-L106)
- The request fails with "Unauthenticated MCP connection unexpectedly supplied a credential" because a connection with no authentication was supplied with a bearer token. [tools/mcp_client.py:109-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L109-L112)
- The request fails with "MCP stdio cannot use bearer credentials" because a stdio connection was supplied with a credential. [tools/mcp_client.py:187-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L187-L188)
- The request fails with "MCP stdio profile resolution did not match durable review" because the resolved profile does not match the reviewed profile, hash, or operation kind. [tools/mcp_client.py:197-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L197-L205)
- If the condition is not met, the system shows "MCP stdio requires POSIX". [tools/mcp_stdio.py:821-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L821-L822)
- Internal checks: BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2480, BR-GEN-2674, BR-GEN-3134, BR-GEN-3138, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-AUTO-23: Rejected with "MCP stdio artifact manifest is invalid" when the artifact count is not between 1 and 32 inclusive [tools/mcp_stdio.py:408-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L408-L409)
- BR-AUTO-24: Rejected with "MCP stdio launch paths must be strings" when any of the immutable root, working directory or executable paths is not text [tools/mcp_stdio.py:423-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L423-L426)
- BR-AUTO-25: Rejected with "MCP stdio paths must be absolute" when any of the immutable root, working directory or executable paths is not absolute [tools/mcp_stdio.py:428-429](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L428-L429)
- BR-AUTO-26: Rejected with "MCP stdio command-evaluation and interpreter-loader options are unsupported" (condition: any argv element equals or starts with an eval, module, require, import or loader option) [tools/mcp_stdio.py:465-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L465-L484)
- BR-AUTO-27: Rejected with "MCP stdio paths must be canonical and symlink-free" when the root, working directory, or executable path differs from its canonical, symlink-free form [tools/mcp_stdio.py:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L440-L441)
- BR-AUTO-28: Rejected with "MCP stdio arguments exceed reviewed bounds" [tools/mcp_stdio.py:388-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L388-L393)
- BR-AUTO-30: Rejected with "MCP stdio profile hash mismatch" when the calculated profile hash does not equal the stored profile hash [tools/mcp_stdio.py:525-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L525-L526)
- BR-AUTO-31: Rejected with "MCP connection changed during draft check" (condition: test check connection conflict when authority revoked raises McpConflict) [tools/mcp_management_routes.py:273-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L273-L276)
- BR-AUTO-32: Rejected with "MCP SDK negotiation did not select a protocol version" when the negotiated protocol version is missing [tools/mcp_client.py:254-255](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L254-L255)
- BR-AUTO-33: Rejected with "MCP stdio cannot use bearer credentials" when the connection's auth method is not none or a bearer token is present [tools/mcp_client.py:187-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L187-L188)
- BR-AUTO-34: Rejected with "Unauthenticated MCP connection unexpectedly supplied a credential" when the connection's auth method is none and a bearer token is supplied [tools/mcp_client.py:109-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L109-L112)
- BR-AUTO-35: Rejected with "HTTP connection unexpectedly carries a stdio profile identity" when the connection carries a deployment profile hash (only when `connection.transport == McpTransport.STREAMABLE_HTTP`) [tools/mcp_client.py:178-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L178-L181)
- BR-AUTO-36: Rejected with "MCP connection loader returned a mismatched record" when the loaded connection's ID differs from the requested connection ID [tools/mcp_client.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L386-L387) [tools/mcp_client.py:222-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L222-L223)
- BR-AUTO-37: Rejected with "MCP deployment profile transport is not assigned" when the connection's transport is not streamable HTTP or the connection has no endpoint [tools/mcp_client.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L105-L106)
- BR-AUTO-38: Rejected with "MCP stdio cannot use bearer credentials" when the connection uses stdio and either its auth method is not none or a bearer token is present [tools/mcp_client.py:388-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L388-L390) [tools/mcp_client.py:224-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L224-L227)
- BR-AUTO-39: Rejected with "MCP stdio operation exceeded its aggregate byte limit" when the aggregate byte count exceeds the maximum total bytes allowed [tools/mcp_stdio.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L1073-L1074) [tools/mcp_stdio.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L1153-L1154)
- BR-AUTO-40: Rejected with "MCP stdio operation exceeded its message limit" when the frame count exceeds the maximum frames allowed [tools/mcp_stdio.py:1089-1090](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L1089-L1090) [tools/mcp_stdio.py:1155-1156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L1155-L1156)
- BR-AUTO-42: Rejected with "MCP stdio shell and package-manager launchers are unsupported" when the executable's lowercased file suffix is .bat, .cmd or .ps1, or its lowercased name is sh, bash, dash, zsh, fish, npm, npx, cmd, powershell or pwsh [tools/mcp_stdio.py:442-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L442-L454)
- BR-AUTO-49: Rejected with "MCP stdio environment exceeds exact allowlist" when the environment has more than 32 entries, any key is outside the exact allowlist, any value is not a string, any key is longer than 128 characters, any value is longer than 2048 characters, any key or value contains a null character, or the combined length of all keys and values exceeds 16 * 1024 [tools/mcp_stdio.py:394-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L394-L407)
- BR-AUTO-50: Rejected with "MCP stdio client frame exceeds its byte limit" when the outbound frame byte length is greater than the outbound frame byte limit [tools/mcp_stdio.py:1149-1150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L1149-L1150)
- BR-AUTO-52: Rejected with "MCP stdio server frame exceeds its byte limit" when the pending bytes plus the next segment, plus one byte when a newline is present, exceed the maximum frame size in bytes [tools/mcp_stdio.py:1080-1081](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L1080-L1081)
- BR-AUTO-54: Rejected when the fence check returns a false result within one second [tools/mcp_stdio.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L669-L670)
- BR-AUTO-55: Rejected with "interpreter needs a canonical entry script as argv[0]" when the profile entry script is not text, or is not an absolute path, or is not in canonical form, or differs from the first argument [tools/mcp_stdio.py:458-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L458-L464)
- BR-AUTO-56: Rejected with "MCP stdio requires POSIX" when the operating system name is not "posix" [tools/mcp_stdio.py:821-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L821-L822)
- BR-AUTO-59: Rejected with "MCP stdio server ended with a truncated frame" when pending data is still outstanding [tools/mcp_stdio.py:1101-1102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L1101-L1102)
- BR-AUTO-60: Rejected with "native profile cannot name an entry script" when an entry script is present on the native profile (only when `profile.runtime_kind == "native"`) [tools/mcp_stdio.py:456-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L456-L457)
- BR-AUTO-61: Rejected with "MCP stdio profile resolution did not match durable review" when the stdio profile does not match the deployment profile identifier of the connection, the profile hash, the reviewed profile hash, or the operation kind [tools/mcp_client.py:197-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L197-L205)
- BR-AUTO-66: Rejected with "MCP stdio requires default selector loop and non-root service identity" (condition: type(loop) is not asyncio.SelectorEventLoop or os.geteuid() == 0) [tools/mcp_stdio.py:827-830](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L827-L830)
- BR-AUTO-67: Rejected with "MCP stdio policy is not canonical JSON" (condition: TypeError, ValueError or UnicodeError raised while serializing policy) [tools/mcp_stdio.py:523-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L523-L524)
- BR-AUTO-73: No rule description is provided for this calculation rule, so no calculation can be stated. [tools/mcp_stdio.py:518-522](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L518-L522)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-159: Draft entity ids must be at most 100 [news/topic-settings.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L55-L55) [goals/models.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L60-L60)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2674: Rejected with "MCP operation deadline expired" when the time remaining before the shared operation deadline is zero or less [tools/mcp_transport.py:92-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_transport.py#L92-L93)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-406: NameRequired [chat/models.py:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L424-L424) [dashboard/gadget-editor.tsx:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L167-L167)
- BR-GEN-719: Draft weight has a value limit [news/topic-settings.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L55-L55)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-13: DueInstantOffsetRequired [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307)
- BR-MCP-07: Invalid workspace name [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292)
- BR-OTH-23: Rule name must be between 1 and 160 characters long [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)

#### Open Questions

- +25 more in the rule catalogue [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
- flow may be incomplete [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUTO-18: Update the daily brief schedule

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-18 [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Goal: The system creates/updates BriefScheduleRow. [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Actors: External client [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Trigger: PUT /api/v1/briefs/schedule [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Side effects (conditional): replay head, ReplayRecord [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
- Confidence: inferred [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:929-929](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L929-L929)

#### Main Flow

1. The external client sends a request to update the daily brief schedule. [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
2. The system validates the hour against its value limit and checks that the timezone is a valid IANA timezone, at least 1 character long, and at most 64 characters long, and at most 100 characters long. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125)
3. The system checks that the request does not break this rule: A valid workspace ID is required; A valid workspace owner is required; Replay batch exceeds its event limit. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)
4. The system creates or updates the brief schedule record. [dashboard/briefs.py:1345-1345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1345-L1345) [dashboard/briefs.py:1346-1351](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1346-L1351)
5. The system calculates the excess and the final sequence, rounding down with floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- The system rejects the request with the message Actual configured flag and original access fence are required when the configured multi-workspace flag is not a boolean or the access fence is not a valid access fence. [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- The system rejects the replay draft with the message Replay draft principal does not match admission when any draft field differs from the admitted principal. [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- The system rejects the timezone with the message Timezone must be a valid IANA timezone. [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1799, BR-GEN-2013, BR-GEN-2123, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-3211, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system creates or updates the brief schedule record. [dashboard/briefs.py:1345-1345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1345-L1345) [dashboard/briefs.py:1346-1351](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1346-L1351)
- The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-AUTO-07: Brief Schedule hour has a value limit [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/models.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L408-L408)
- BR-AUTO-17: Brief Schedule timezone must pass its custom check [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)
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
- BR-GEN-635: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-637: Time zone must be at least 1 characters long [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-42: Source time zone must be at most 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)



### UC-AUTO-13: Preview automation rule

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-13 [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Goal: Let an authenticated user preview how an automation rule would behave on a sample before it runs. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Actors: Any authenticated user [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Trigger: Any authenticated user chooses "Preview" on Rule editor [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Confidence: inferred [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

> Note: flow may be incomplete [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Preconditions

- Requires account write, workspace read. [automations/routes.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L469-L469) [automations/routes.py:470-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L470-L470)

#### Main Flow

1. Any authenticated user chooses Preview in the Rule editor. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request provides exactly one of a stored rule or an inline definition. [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
5. The system checks that the preview request is valid. [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)
6. The system reads the Automation schedule for the rule being previewed. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the request does not provide exactly one source, the system rejects it with the message "provide exactly one of automation_id or definition". [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
- If a sample field is not a declared trigger field or has the wrong type, the system rejects it with the message "sample field '{key}' is not a valid {trigger_type} field". [automations/conditions.py:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/conditions.py#L75-L76)
- Internal checks: BR-AUTO-44, BR-AUTO-53, BR-AUTO-63, BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-828, BR-GEN-924 [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)

#### Business Rules

- BR-AUTO-01: Automation definition actions may contain at least 1 items [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)
- BR-AUTO-02: Automation definition conditions must be at most MAX_CONDITIONS characters long [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277)
- BR-AUTO-15: Preview sample must be at most 16 characters long [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396)
- BR-AUTO-22: Rejected with "provide exactly one of automation_id or definition" when the automation ID and the inline definition are both absent or both present [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
- BR-AUTO-44: Rejected when no live (non-deleted) automation owned by the acting owner is found for the given id [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)
- BR-AUTO-53: Rejected with "cron must have five fields" when the cron expression does not have exactly five tokens [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86)
- BR-AUTO-63: Rejected with "invariant violated: snapshot must not be None" when the snapshot is missing [temporal/_delete.py:1292-1293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_delete.py#L1292-L1293) [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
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
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REP-114: Rejected with "sample field '{key}' is not a valid {trigger_type} field" when a preview sample field is not declared for the trigger type or its value does not match the declared field type [automations/conditions.py:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/conditions.py#L75-L76)
- BR-REP-33: String value must be at most 500 [automations/conditions.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/conditions.py#L46-L46)

#### Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Open Questions

- flow may be incomplete [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUTO-14: Create a blank scheduled task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-14 [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Goal: Let an authenticated user start a new blank scheduled task in the Scheduled tasks workspace and preview it safely. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Actors: Any authenticated user [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Trigger: Any authenticated user chooses "Blank task" on Scheduled tasks workspace [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
- Confidence: inferred [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

> Note: flow may be incomplete [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Preconditions

- Requires account write, workspace read. [automations/routes.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L469-L469) [automations/routes.py:470-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L470-L470)

#### Main Flow

1. Any authenticated user chooses Blank task in the Scheduled tasks workspace. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that exactly one source is provided, either a stored rule or an inline definition. [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
5. The system sends the preview request to the server. [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)
6. The system reads the Automation schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If both or neither of a stored rule and an inline definition are given, the system rejects the request and asks the user to provide exactly one of them. [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
- If a sample value is not a declared field of the trigger type or does not have the expected type, the system rejects the preview and reports which sample field is invalid. [automations/conditions.py:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/conditions.py#L75-L76)
- Internal checks: BR-AUTO-44, BR-AUTO-53, BR-AUTO-63, BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-828, BR-GEN-924 [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)

#### Business Rules

- BR-AUTO-01: Automation definition actions may contain at least 1 items [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)
- BR-AUTO-02: Automation definition conditions must be at most MAX_CONDITIONS characters long [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277)
- BR-AUTO-15: Preview sample must be at most 16 characters long [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396)
- BR-AUTO-22: Rejected with "provide exactly one of automation_id or definition" when the automation ID and the inline definition are both absent or both present [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
- BR-AUTO-44: Rejected when no live (non-deleted) automation owned by the acting owner is found for the given id [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)
- BR-AUTO-53: Rejected with "cron must have five fields" when the cron expression does not have exactly five tokens [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86)
- BR-AUTO-63: Rejected with "invariant violated: snapshot must not be None" when the snapshot is missing [temporal/_delete.py:1292-1293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_delete.py#L1292-L1293) [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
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
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REP-114: Rejected with "sample field '{key}' is not a valid {trigger_type} field" when a preview sample field is not declared for the trigger type or its value does not match the declared field type [automations/conditions.py:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/conditions.py#L75-L76)
- BR-REP-33: String value must be at most 500 [automations/conditions.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/conditions.py#L46-L46)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Open Questions

- flow may be incomplete [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUTO-16: Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-16 [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Goal: The system checks a condition that the request must meet. [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Actors: Any authenticated user [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Trigger: Any authenticated user chooses "Run history" on Automation settings [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Confidence: inferred [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:578-578](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L578-L578) [automations/routes.py:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L579-L579)

#### Main Flow

1. Any authenticated user opens Automation settings and chooses "Run history". [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
2. The system checks whether the workspace has become outdated while the response is being read. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks again whether the workspace has become outdated before the result is shown. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response indicates success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Automation settings [automations/rule-list.tsx:150-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L150-L252)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)



### UC-AUTO-17: Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-17 [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Goal: The system checks a condition that the request must meet. [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Actors: Any authenticated user [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Trigger: Any authenticated user chooses "Run history" on Scheduled tasks workspace [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
- Confidence: inferred [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:578-578](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L578-L578) [automations/routes.py:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L579-L579)

#### Main Flow

1. Any authenticated user opens Scheduled tasks workspace and chooses "Run history". [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
2. The system checks whether the workspace has become out of date after reading the reply. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks again whether the workspace is out of date before processing the reply body. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the server reported a successful response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)



### UC-AUTO-19: View/Search Automation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-19 [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
- Goal: not stated [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
- Actors: Any authenticated user [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
- Trigger: Any authenticated user starts "View/Search Automation" on Automation settings [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
- Confidence: inferred [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)

#### Preconditions

- Requires account, workspace read. [automations/routes.py:135-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L135-L135) [automations/routes.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L136-L136)

#### Main Flow

1. Any authenticated user starts "View/Search Automation" on Automation settings. [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads Automation schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- Internal checks: BR-AUTO-53, BR-AUTO-63, BR-AUTO-65, BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-828, BR-GEN-924 [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86) [temporal/_delete.py:1292-1293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_delete.py#L1292-L1293)

#### Business Rules

- BR-AUTO-20: Trigger type must be at most 32 characters long [automations/routes.py:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L139-L139)
- BR-AUTO-53: Rejected with "cron must have five fields" when the cron expression does not have exactly five tokens [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86)
- BR-AUTO-63: Rejected with "invariant violated: snapshot must not be None" when the snapshot is missing [temporal/_delete.py:1292-1293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_delete.py#L1292-L1293) [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311)
- BR-AUTO-65: Rejected with "cron step must be at least 1" when the cron step value is less than 1 [automations/scheduler.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L58-L59)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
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
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Automation settings [automations/rule-list.tsx:150-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L150-L252)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)



### UC-AUTO-20: get capabilities

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-20 [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
- Goal: not stated [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
- Actors: Any authenticated user [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
- Trigger: Any authenticated user starts "get capabilities" on Rule editor [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
- Confidence: inferred [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)

#### Preconditions

- Requires account, workspace read. [automations/routes.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L179-L179) [automations/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L180-L180)

#### Main Flow

1. Any authenticated user starts "get capabilities" on Rule editor. [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62)
- If the condition is not met, the system shows "MCP deployment policy keys must contain only an origin". [core/mcp_endpoint.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L60-L61)
- Internal checks: BR-GEN-1564, BR-GEN-1927, BR-GEN-2278, BR-GEN-935, BR-OTH-148, BR-OTH-183 [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) [tools/webhook.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L77-L86)

#### Business Rules

- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1927: Rejected with "Webhook CIDRs must be bounded private or loopback networks" when a webhook CIDR has a zero-length prefix, is an IPv6 network mapped to IPv4, or is not contained in any allowed private or loopback network [tools/webhook.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L77-L86)
- BR-GEN-20: Call webhook action alias must match the required format [automations/schemas.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L217-L217) [automations/routes.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L367-L367)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2278: Rejected with "WEBHOOK_PROFILES must contain at most 32 aliases" when the value is not a dictionary, or it holds more than 32 entries [tools/webhook.py:44-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L44-L45)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-935: Rejected with "WEBHOOK_PROFILES contains an invalid alias" [tools/webhook.py:59-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L59-L70)
- BR-OTH-148: Rejected with "MCP endpoint URL is invalid" when the value is not a string, or it is empty, or it contains any character whose code point is below 0x20 [core/mcp_endpoint.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L17-L18)
- BR-OTH-171: Rejected with "MCP deployment policy keys must contain only an origin" when origin-only mode is on and the path is not "/" [core/mcp_endpoint.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L60-L61)
- BR-OTH-183: Rejected with "MCP endpoint port must be between 1 and 65535" when the MCP endpoint port equals 0 [core/mcp_endpoint.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L40-L41)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)



### UC-AUTO-22: View/Search Automation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-22 [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
- Goal: not stated [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
- Actors: Any authenticated user [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
- Trigger: Any authenticated user chooses "Export as Markdown" on Task schedule line [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
- Confidence: inferred [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)

#### Preconditions

- Requires account, workspace read. [automations/routes.py:485-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L485-L485) [automations/routes.py:486-486](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L486-L486)

#### Main Flow

1. Any authenticated user opens Task schedule line and chooses "Export as Markdown". [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads Automation schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- Internal checks: BR-AUTO-44, BR-AUTO-53, BR-AUTO-63, BR-AUTO-65, BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-828, BR-GEN-924 [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)

#### Business Rules

- BR-AUTO-44: Rejected when no live (non-deleted) automation owned by the acting owner is found for the given id [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)
- BR-AUTO-53: Rejected with "cron must have five fields" when the cron expression does not have exactly five tokens [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86)
- BR-AUTO-63: Rejected with "invariant violated: snapshot must not be None" when the snapshot is missing [temporal/_delete.py:1292-1293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_delete.py#L1292-L1293) [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311)
- BR-AUTO-65: Rejected with "cron step must be at least 1" when the cron step value is less than 1 [automations/scheduler.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L58-L59)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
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
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Task schedule line [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)



### UC-AUTO-21: View/Search Automation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AUTO-21 [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
- Goal: not stated [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
- Actors: Any authenticated user [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
- Trigger: Any authenticated user chooses "Open thread" on Scheduled tasks workspace [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
- Confidence: inferred [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)

#### Preconditions

- Requires account, workspace read. [automations/routes.py:557-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L557-L557) [automations/routes.py:558-558](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L558-L558)

#### Main Flow

1. Any authenticated user opens Scheduled tasks workspace and chooses "['Open thread', 'Run history']". [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- Internal checks: BR-AUTO-44, BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-828, BR-GEN-924 [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)

#### Business Rules

- BR-AUTO-44: Rejected when no live (non-deleted) automation owned by the acting owner is found for the given id [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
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
- BR-GEN-321: Limit must be at least 1 [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-23: Search Request limit must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)



## Screens

| Screen | Route |
|---|---|
| Automation settings [automations/rule-list.tsx:150-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L150-L252) | — |
| Brief task editor [automations/brief-task-editor.tsx:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/brief-task-editor.tsx#L316-L319) | — |
| Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191) | — |
| Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507) | — |
| Task schedule line  | — |

## Data

- Automation rule [automations/models.py:28-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L28-L73)
- Automation Rule Version [automations/models.py:76-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L76-L97)
- Automation schedule [automations/models.py:162-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L162-L179)
- BriefScheduleRow 
- BrowserPageEvidence 
- BrowserReadJob 
- replay head [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Scheduled automations and daily briefs](fn-rules--cap-10e20e47) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278) [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-9 | Which business capability do the labels of cap-10e20e47 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-AUTO-15 | `read_brief_schedule` [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) |
| UC-AUTO-08 | `get_connection_route` [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) |
| UC-AUTO-01 | `cancel_browser_job_route` [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230) |
| UC-AUTO-07 | `draft_check_route` [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) |
| UC-AUTO-18 | `save_brief_schedule` [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) |
| UC-AUTO-04 | `deleteAutomation` [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-05 | `deleteAutomation` [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-06 | `deleteAutomation` [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-09 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-10 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-11 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-12 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-02 | `createAutomation` [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUTO-03 | `createAutomation` [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUTO-13 | `previewAutomation` [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUTO-14 | `previewAutomation` [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUTO-16 | `runAutomation` [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUTO-17 | `runAutomation` [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUTO-19 | — [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) |
| UC-AUTO-20 | — [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149) |
| UC-AUTO-22 | — [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144) |
| UC-AUTO-21 | — [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213) |
