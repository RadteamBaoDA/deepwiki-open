# Workspace knowledge capture and grounded chat

## What It Is For

Workspace knowledge capture and grounded chat lets an owner gather external data into workspace knowledge and then ask questions about that knowledge in chat. Chat answers are streamed with citations drawn from the workspace's own data, so readers can see which material supports each answer. [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) [knowledge/api.ts:337-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L337-L337) External clients can reach chat templates only after their actor, workspace, membership role and membership revision have been validated. [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)

## Who Uses It

- browser.owner_principal
- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-OWN-13 | GET /api/v1/auth/setup-status Share document | command | External client [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-10 | Retrieve chat templates for an external client | command | External client [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) |
| UC-OWN-11 | Read agent run activity for a conversation | command | External client [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) |
| UC-OWN-12 | [Read live map configuration for an external client](fn-uc--UC-OWN-12) | command | External client [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) |
| UC-OWN-08 | [Deliver live map events](fn-uc--UC-OWN-08) | command | External client [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| UC-OWN-16 | [Serve live-map weather tiles to external clients](fn-uc--UC-OWN-16) | command | External client [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) |
| UC-OWN-09 | [GET /api/v1/realtime/snapshot Share document](fn-uc--UC-OWN-09) | command | Any authenticated user [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) |
| UC-OWN-04 | Submit an agent read crawl request | command | External client [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) |
| UC-OWN-05 | Preview an RSS feed through the browser service | command | External client [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) |
| UC-OWN-03 | [Approve a pending agent action](fn-uc--UC-OWN-03) | command | External client [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) |
| UC-OWN-07 | [Deny a pending agent action approval](fn-uc--UC-OWN-07) | command | External client [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) |
| UC-OWN-06 | [Accept external document submission](fn-uc--UC-OWN-06) | command | External client [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) |
| UC-OWN-01 | [Create owner Share document](fn-uc--UC-OWN-01) | command | Any authenticated user [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
| UC-OWN-14 | Submit response input in chat session | command | Any authenticated user [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) |
| UC-OWN-15 | [Accept workspace invitation](fn-uc--UC-OWN-15) | command | Any authenticated user [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |
| UC-OWN-02 | [Collect web job Source Observation](fn-uc--UC-OWN-02) | command | Any authenticated user [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) |
| UC-OWN-18 | View/Search Owner | query | Any authenticated user [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) |
| UC-OWN-17 | View/Search Owner | query | Any authenticated user [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900) |

### UC-OWN-13: GET /api/v1/auth/setup-status Share document

#### Summary

- Id: UC-OWN-13 [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
- Goal: The system checks the entered data (Id must match the required format; Terms version must match the required format). [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
- Actors: External client [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
- Trigger: GET /api/v1/auth/setup-status [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
- Confidence: confirmed [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)

#### Main Flow

1. External client calls GET /api/v1/auth/setup-status. [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
2. The request is checked so that the identifier matches its required format and the terms version matches its required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)

#### Business Rules

- BR-AUT-188: For the listed operations and the Live Map credential put, no calculation is defined. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-CONN-70: For the listed operations, the calculation applies when the state is complete or completed, and the onboarding step is saved with the current UTC time. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3601: For the listed operations, the lifecycle settings retention use and the onboarding step save are included, and no calculation is defined for them. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-626: Row terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GOA-04: Row citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-150: For the listed operations, the calculation applies when the state is active. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-349: For the listed operations, no calculation is defined. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)



### UC-OWN-10: Retrieve chat templates for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-10 [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
- Goal: Give an external client access to the chat template list only after its actor, workspace, membership role and membership revision have been validated. [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
- Actors: External client [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
- Trigger: GET /api/v1/chat/templates [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
- Confidence: inferred [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)

#### Main Flow

1. An external client requests the list of chat templates through the chat templates endpoint. [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
2. The request input is checked to confirm that the identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the acting user is identified by a positive ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that the membership revision is a positive number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- The request fails with the message "Workspace not found" when no workspace context can be resolved for the account. [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)



### UC-OWN-11: Read agent run activity for a conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-11 [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
- Goal: The system checks that the request does not break this rule: Conversation not found. [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
- Actors: External client [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
- Trigger: GET /api/v1/conversations/{Conversation}/agent-runs/{run_id}/activity [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
- Confidence: inferred [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)

#### Main Flow

1. An external client requests the activity of a specific agent run within a specific conversation. [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
2. The system checks that the conversation and run identifiers match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the requesting user identity is a positive actor ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: Workspace owner required. [chat/routes.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L336-L337)
5. The system checks that the conversation exists in the requester's workspace. [chat/routes.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L344-L345)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "Workspace owner required". [chat/routes.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L336-L337)
- If the condition is not met, the system shows "Conversation not found". [chat/routes.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L344-L345)
- If the condition is not met, the system shows "This temporary conversation has expired". [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1159: Rejected with "Conversation not found" when the conversation is missing (state: None) [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) [chat/routes.py:917-918](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L917-L918)
- BR-GEN-1161: Rejected with "This temporary conversation has expired" when the conversation is ephemeral, its expiry is missing or no later than now, and its state is None or expired [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)



### UC-OWN-04: Submit an agent read crawl request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-04 [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
- Goal: Let an external client start a bounded browser crawl for an agent read only when its request and target URL pass validation and safety checks. [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
- Actors: External client [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
- Trigger: POST /agent-reads/instance/crawl [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
- Confidence: inferred [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)

#### Main Flow

1. An external client submits a browser crawl request for an agent read. [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
2. The system checks the request arguments against the allowed limits: backend revision at least 1, connector revision at least 1, source generation at least 1, max depth between 0 and 2, max pages at least 1 and at most 10 (and at most 3 under the stricter browser rule), timeout seconds between 1 and 60, mode in the required format, and packaged collection wake timeout within range. [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks that the request carries a bearer token that matches the configured browser service token. [connectors/crawl.py:853-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L853-L853)
4. The system checks that the target URL is a credential-free HTTP or HTTPS address. [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
5. The system resolves the target host and checks that every resolved address is public. [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
6. The system calculates the minimum rating threshold for the request filter. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Only credential-free HTTP(S) URLs are allowed". [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- If the condition is not met, the system shows "URL resolves to a non-public address". [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- If the condition is not met, the system shows "Web URL has no host". [connectors/crawl.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L108-L109)
- If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- If the condition is not met, the system shows "Web host did not resolve to a public address". [connectors/crawl.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L112-L113)
- If the condition is not met, the request is rejected (value error). [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- The request fails with the message "Web redirect has no location" when a redirect response carries no location. [connectors/crawl.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L149-L150)
- The request fails with the message "Web redirect limit exceeded" when the redirect limit is exceeded. [connectors/crawl.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L153-L154)
- The request fails with the message "Web response was not received" when no web response is received. [connectors/crawl.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L155-L156)
- If the condition is not met, the system shows "_BROWSER_LIMIT_DETAIL". [connectors/crawl.py:169-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L169-L170)
- If the condition is not met, the system shows "_BROWSER_LIMIT_DETAIL". [connectors/crawl.py:174-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L174-L175)
- If Browser job max pages is invalid, the system shows "Browser request arguments are invalid". [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- If timeoutseconds is invalid, the system shows "Packaged collection wake timeout is out of range". [service/schemas.py:254-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L254-L254) [service/packaged.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L266-L267)

#### Business Rules

- BR-AIS-04: Backend revision must be at least 1 [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33)
- BR-AIS-07: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-1913: Rejected when the mode is neither 'catalog' nor 'upcoming' (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-1998: Rejected when no addresses are supplied, or any address is not public (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-1999: Rejected with "URL resolves to a non-public address" when no addresses are supplied, or any address is not a public address [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- BR-GEN-2505: Rejected with "Only credential-free HTTP(S) URLs are allowed" when the URL's scheme is not http or https, or it has no hostname, or it includes a username or a password [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-359: Crawl max depth must be between 0 and 2 [service/schemas.py:1087-1087](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1087-L1087)
- BR-GEN-360: Crawl max depth must be between 0 and 2 [service/schemas.py:1087-1087](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1087-L1087)
- BR-GEN-361: Max depth has a value limit [service/schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L253-L253)
- BR-GEN-3650: The media proxy, media tile, instance crawl, message creation, lookup and model listing have no calculation details supplied. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-368: Max pages must be between 1 and 3 [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367)
- BR-GEN-370: Crawl max pages must be between 1 and 10 [service/schemas.py:1086-1086](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1086-L1086)
- BR-GEN-371: Max pages must be between 1 and 3 [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367)
- BR-GEN-373: Crawl max pages must be between 1 and 10 [service/schemas.py:1086-1086](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1086-L1086)
- BR-GEN-374: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-38: Crawl backend revision must be at least 1 [service/schemas.py:1083-1083](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1083-L1083)
- BR-GEN-391: Mode must pass its custom check [chat/ui_theme.py:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/ui_theme.py#L23-L23)
- BR-GEN-392: Crawl mode must match the required format [service/schemas.py:1085-1085](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1085-L1085)
- BR-GEN-582: Crawl source generation must be at least 1 [service/schemas.py:1081-1081](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1081-L1081)
- BR-GEN-586: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-GEN-629: Crawl timeout seconds must be between 1 and 60 [service/schemas.py:1088-1088](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1088-L1088)
- BR-GEN-630: Crawl timeout seconds must be between 1 and 60 [service/schemas.py:1088-1088](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1088-L1088)
- BR-GEN-631: Packaged collection wake timeout is out of range [service/schemas.py:254-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L254-L254) [service/packaged.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L266-L267)
- BR-GEN-83: Crawl connector revision must be at least 1 [service/schemas.py:1082-1082](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1082-L1082)
- BR-OWN-104: Rejected with "Web response was not received" when the crawl response is missing [connectors/crawl.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L155-L156)
- BR-OWN-130: Rejected with "_BROWSER_LIMIT_DETAIL" when the declared length exceeds the maximum byte limit minus the bytes already recorded in the state [connectors/crawl.py:169-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L169-L170)
- BR-OWN-132: Rejected with "_BROWSER_LIMIT_DETAIL" when the bytes count is greater than the maximum allowed bytes [connectors/crawl.py:174-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L174-L175)
- BR-OWN-55: Rejected with "Web redirect limit exceeded" [connectors/crawl.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L153-L154)
- BR-OWN-71: Rejected with "Web host did not resolve to a public address" when no target addresses are provided [connectors/crawl.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L112-L113)
- BR-OWN-85: Rejected with "Web redirect has no location" when no location is given [connectors/crawl.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L149-L150)
- BR-OWN-87: Rejected with "Web URL has no host" when the parsed address has a hostname [connectors/crawl.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L108-L109)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)



### UC-OWN-05: Preview an RSS feed through the browser service

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-05 [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
- Goal: Give an external client a safe, bounded preview of an RSS feed after authentication, input validation, and destination checks. [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
- Actors: External client [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
- Trigger: POST /agent-reads/instance/rss [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
- Confidence: inferred [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

> Note: +2 more in the rule catalogue [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
> Note: flow may be incomplete [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

#### Main Flow

1. An external client sends an RSS preview read request to the agent read service. [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
2. The system validates the cursor so that it is at most 4096 characters long, at most 512 characters long, at most 60 characters long, at most 1024 characters long, and at most 2048 characters long. [service/schemas.py:1072-1072](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1072-L1072) [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332)
3. The system checks a condition that the request must meet. [connectors/crawl.py:875-875](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L875-L875)
4. The system checks that the request does not break this rule: A browser job is already running. [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85)
5. The system checks that the target URL is a credential-free HTTP or HTTPS address. [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
6. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A browser job is already running". [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85)
- If the condition is not met, the system shows "Only credential-free HTTP(S) URLs are allowed". [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- If the condition is not met, the system shows "URL resolves to a non-public address". [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- The request is refused as an unsafe destination because the URL host has no resolved addresses or at least one resolved address is not public. [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- The request is refused with the message "Tool calling is recorded as unsupported for this model" because tool calling is already known to be unsupported for this model. [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- The provider payload is refused as a provider payload error because the body is missing, empty, or not in byte form. [providers/news.py:301-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L301-L302)
- The provider payload is refused as a provider payload error because the feed body is larger than the allowed maximum size. [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- The provider payload is refused as a provider payload error because the declared encoding is not UTF-8. [providers/news.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L310-L311)
- The provider payload is refused as a provider payload error because the feed contains a DOCTYPE or ENTITY declaration. [providers/news.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L313-L314)
- The draft is refused with an error because its name is blank after trimming spaces. [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- The source is refused with an error because no provider source type is available, meaning the source type is missing or set to manual. [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)

#### Business Rules

- BR-GEN-118: Rss cursor must be at most 4096 characters long [service/schemas.py:1072-1072](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1072-L1072)
- BR-GEN-1643: Rejected when the body is greater than the maximum allowed size [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1998: Rejected when no addresses are supplied, or any address is not public (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-1999: Rejected with "URL resolves to a non-public address" when no addresses are supplied, or any address is not a public address [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- BR-GEN-2505: Rejected with "Only credential-free HTTP(S) URLs are allowed" when the URL's scheme is not http or https, or it has no hostname, or it includes a username or a password [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-747: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-792: Rejected when the source type is missing or is 'manual' (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-GEN-873: Rejected with "A browser job is already running" when the job lock is held while the job is in the running state [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85) [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730)
- BR-GOA-07: Cursor must be between 1 and 512 characters long [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332) [news/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L103-L103)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OWN-121: Rejected with "RSS pagination exceeded the 25 MiB limit" when the total bytes exceed the RSS maximum bytes limit [connectors/n8n.py:472-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L472-L473) [connectors/n8n.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L501-L502)
- BR-OWN-39: Rejected when the lowercased input contains a doctype declaration or an entity declaration [providers/news.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L313-L314)
- BR-OWN-52: Rejected when the declared encoding is present and is not UTF-8 [providers/news.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L310-L311)
- BR-OWN-77: Rejected when the body is not bytes or a bytearray or the body is empty [providers/news.py:301-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L301-L302)
- BR-OWN-84: Rejected with "RSS redirect has no location" when no location is given (only when `response.is_redirect`) [connectors/n8n.py:492-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L492-L493)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

#### Open Questions

- +2 more in the rule catalogue [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
- flow may be incomplete [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OWN-14: Submit response input in chat session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-14 [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
- Goal: The system validates the request. [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
- Actors: Any authenticated user [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
- Trigger: Any authenticated user submits Use chat session commands handle submit input [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
- Confidence: inferred [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)

#### Main Flow

1. Any authenticated user submits a response input from the chat session commands. [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [chat/schemas.py:869-869](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L869-L869) [chat/schemas.py:868-868](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L868-L868)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor identifier is not a positive whole number, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the email identifier is longer than 320 characters, does not contain exactly one @, or contains whitespace, the system rejects it with "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If no workspace context can be resolved for the account, the system rejects the request with "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-01: Invalid_answer [chat/schemas.py:869-869](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L869-L869) [chat/user_input.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L112-L112)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-22: Submit request id must be at most 64 characters long [chat/schemas.py:868-868](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L868-L868)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Use chat session commands handle submit input [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)



### UC-OWN-18: View/Search Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-18 [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
- Goal: not stated [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
- Actors: Any authenticated user [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
- Trigger: Any authenticated user starts "View/Search Owner" on the screen [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
- Confidence: inferred [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

> Note: +17 more in the rule catalogue [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

#### Preconditions

- Requires account. [realtime/routes.py:697-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L697-L697)

#### Main Flow

1. Any authenticated user starts "View/Search Owner" on the screen. [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
2. The system validates the request. [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
3. The system reads replay head. [realtime/service.py:990-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L990-L997)
4. The system checks that the request does not break this rule: Replay cursor is invalid. [realtime/routes.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L717-L718)
5. The system checks that the request does not break this rule: Replay cursor is ahead of the current stream. [realtime/routes.py:720-721](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L720-L721)
6. The system checks that the request does not break this rule: Realtime connection limit reached. [realtime/routes.py:749-752](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L749-L752)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the system shows "Authentication required". [realtime/routes.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L385-L386)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "Authentication required". [realtime/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L392-L393)
- If the condition is not met, the request is rejected (http exception). [realtime/routes.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L400-L401)
- If the condition is not met, the system shows "Workspace not found". [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A typed replay scope is required". [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the code is missing [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1567: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner and member access is not permitted for the operation [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or its user differs from the actor, or its membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GOA-07: Cursor must be between 1 and 512 characters long [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332) [news/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L103-L103)
- BR-OWN-106: Rejected with "Authentication required" when the response status is 401 [core/realtime-connection.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L59-L59)
- BR-OWN-114: Rejected with "Realtime connection limit reached" when acquiring the semaphore does not complete within a 0.01 second timeout, and the state is complete [realtime/routes.py:749-752](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L749-L752)
- BR-OWN-115: Rejected with "Replay cursor sequence is too large" when the sequence exceeds the maximum replay sequence [realtime/service.py:325-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L325-L326)
- BR-OWN-120: Rejected with "Replay cursor epoch is not canonical" when the epoch value differs from the epoch text provided [realtime/service.py:322-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L322-L323)
- BR-OWN-23: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306)
- BR-OWN-31: Rejected when the attempt is not the current attempt [core/realtime-connection.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L58-L58)
- BR-OWN-33: Rejected when the value is a valid graph event [core/realtime-events.ts:334-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L334-L334)
- BR-OWN-34: Rejected when the value is a valid index event [core/realtime-events.ts:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L330-L330)
- BR-OWN-35: Rejected when the value is a valid source knowledge event [core/realtime-events.ts:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L346-L346)
- BR-OWN-36: Rejected when the value is a valid timeline collection event [core/realtime-events.ts:342-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L342-L342)
- BR-OWN-37: Rejected when the timeline event value is not valid [core/realtime-events.ts:338-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L338-L338)
- BR-OWN-38: Rejected when the value is empty, is not an object, or its schema version is not 1 [core/realtime-events.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L52-L52)
- BR-OWN-49: Rejected with "Authentication required" when the current record is None, with state None [realtime/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L392-L393)
- BR-OWN-50: Rejected when the current ID is not 1 (code workspace_required) (only when `selected is None`) [realtime/routes.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L397-L398)
- BR-OWN-58: Rejected with "Realtime replay storage unavailable" [realtime/service.py:1000-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L1000-L1005)
- BR-OWN-59: The condition of this rule could not be worded in business terms. (code workspace_selection_conflict) [realtime/routes.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L400-L401)
- BR-OWN-60: Rejected with "Replay cursor is ahead of the current stream" when the initial epoch equals the head epoch and the initial sequence is greater than the head sequence [realtime/routes.py:720-721](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L720-L721)
- BR-OWN-68: Rejected with "Replay cursor is too long" when the length of the value exceeds the maximum cursor length [realtime/service.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L315-L316)
- BR-OWN-69: Rejected with "Replay cursor is malformed" when the match is None [realtime/service.py:318-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L318-L319)
- BR-OWN-76: Rejected with "Authentication required" when the account is not a readable account record [realtime/routes.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L385-L386)
- BR-OWN-97: Rejected with "Replay cursor is invalid" when the selected cursor cannot be parsed as a valid value [realtime/routes.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L717-L718)
- BR-OWN-99: Rejected with "Replay cursor is ahead of the current stream" when the position epoch equals the head epoch and the position sequence is greater than the head sequence [realtime/routes.py:584-587](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L584-L587)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

#### Open Questions

- +17 more in the rule catalogue [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)



### UC-OWN-17: View/Search Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-17 [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
- Goal: not stated [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
- Actors: Any authenticated user [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
- Trigger: Any authenticated user starts "View/Search Owner" on Share document [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
- Confidence: inferred [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)

#### Preconditions

- Requires account. [workspaces/routes.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L229-L229) [workspaces/routes.py:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L302-L302)

#### Main Flow

1. Any authenticated user opens Share document and chooses "['Share', 'list workspace members']". [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads WorkspaceMembership. [workspaces/public.py:418-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L418-L422)
6. The system recalculates size. [workspaces/public.py:421-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L421-L421)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace not found". [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371)
- If the condition is not met, the system shows "Resource not found". [workspaces/public.py:883-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L883-L884)

#### Business Rules

- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2838: Rejected with "Workspace not found" when the access scope is missing [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369) [workspaces/public.py:865-866](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L865-L866)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-322: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-GEN-3618: The condition of this rule could not be worded in business terms. [workspaces/public.py:387-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L387-L387) [workspaces/public.py:421-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L421-L421)
- BR-OWN-100: Rejected with "Resource not found" when the projection is None or the projection is not available, while the state is None [workspaces/public.py:883-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L883-L884)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Share document [knowledge/document-sharing.tsx:128-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L128-L173)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)



## Screens

| Screen | Route |
|---|---|
| Chat document preview [chat/chat-document-preview.tsx:69-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-document-preview.tsx#L69-L96) | — |
| Document detail [knowledge/document-detail.tsx:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L60-L60) | — |
| Google connect  | — |
| Share document [knowledge/document-sharing.tsx:128-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L128-L173) | — |
| Native google  | — |
| Process ingestion event  | — |
| Builtin pick step [sources/builtin-sources.tsx:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L370-L371) | — |
| Use chat session commands handle submit input  | — |

## Data

- Agent Activity Link [chat/models.py:301-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L301-L354)
- Agent Action Approval [agents/models.py:209-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L209-L268)
- Agent Action Effect [agents/models.py:326-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L326-L378)
- Agent Run [agents/models.py:28-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L28-L148)
- Agent Tool Call [agents/models.py:151-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L151-L199)
- Login session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- DocumentChunk 
- Share document [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- replay head [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 
- Source Observation [ingestion/models.py:149-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L149-L182)
- Workspace 
- WorkspaceMembership 
- WorkspaceShare 

## Rules

The business rules of this feature are listed in [Business Rules: Workspace knowledge capture and grounded chat](fn-rules--cap-9056fbe1) [chat/schemas.py:869-869](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L869-L869) [chat/user_input.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L112-L112).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-4 | Which business capability do the labels of cap-9056fbe1 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-OWN-13 | `setup_status` [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-10 | `list_chat_templates` [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) |
| UC-OWN-11 | `read_agent_activity` [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) |
| UC-OWN-12 | `read_config` [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) |
| UC-OWN-08 | `events` [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| UC-OWN-16 | `weather` [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) |
| UC-OWN-09 | `get_snapshot` [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) |
| UC-OWN-04 | `collect` [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) |
| UC-OWN-05 | `collect_rss` [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) |
| UC-OWN-03 | `approve_action` [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) |
| UC-OWN-07 | `deny_action` [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) |
| UC-OWN-06 | `create_document` [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) |
| UC-OWN-01 | `SetupPage` [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
| UC-OWN-14 | `submitResponseInput` [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) |
| UC-OWN-15 | `useInviteRequests` [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |
| UC-OWN-02 | `_collect_web_job` [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) |
| UC-OWN-18 | — [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) |
| UC-OWN-17 | — [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900) |
