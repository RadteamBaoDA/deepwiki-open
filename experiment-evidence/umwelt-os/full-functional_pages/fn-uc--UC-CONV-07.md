# UC-CONV-07: Delete conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CONV-07 [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Goal: A user removes a chat conversation from the workspace after the system confirms the request is valid and cleans up related agent and browser records. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Actors: Any authenticated user [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Trigger: Any authenticated user chooses "Delete conversation" on Delete conversation dialog [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Side effects (conditional): Agent Tool Invocation, BrowserPageEvidence, BrowserReadJob, ChatTemplate [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Confidence: inferred [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

> Note: +1 more in the rule catalogue [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
> Note: flow may be incomplete [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Preconditions

- Agent Action Approval status is one of: approved, pending. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Agent External Action Record state is one of: in_flight, reserved. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Main Flow

1. Any authenticated user chooses Delete conversation in the Delete conversation dialog. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
2. The system checks that the request does not break this rule: is stale(); response.ok; Page number has a value limit; Raw content must be at most 5242880; Max pages has a value limit; Tool slot has a value limit. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system deletes the Conversation. [chat/routes.py:582-582](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L582-L582)
4. The system reads Agent Activity Share Link, Account Owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [_public/agents.py:454-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/agents.py#L454-L461)
5. The system moves Agent Action Approval and Agent External Action Record items from approved, in_flight, pending, or reserved to cancelled, failed, or requires_review. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113)
6. The system may update the Agent Tool Invocation. [_public/lifecycle.py:161-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L161-L167)
7. The system reads the Browser Read Job. [tools/public.py:734-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L734-L738)
8. The system may delete or update the Browser Page Evidence, Browser Read Job, and Chat Template. [tools/public.py:746-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L746-L748) [tools/public.py:750-757](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L750-L757)
9. The system deletes the Conversation. [_public/conversations.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L110-L110)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "An explicit Agents workspace scope is required". [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- If the condition is not met, the system shows "Workspace owner required". [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49)
- If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51)
- If the condition is not met, the system shows "An explicit workspace scope is required". [tools/public.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L717-L718)

## Postconditions

- The system deletes the Conversation. [chat/routes.py:582-582](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L582-L582)
- The system moves Agent Action Approval and Agent External Action Record items from approved, in_flight, pending, or reserved to cancelled, failed, or requires_review. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113)
- The system may update the Agent Tool Invocation. [_public/lifecycle.py:161-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L161-L167)
- The system may delete or update the Browser Page Evidence, Browser Read Job, and Chat Template. [tools/public.py:746-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L746-L748) [tools/public.py:750-757](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L750-L757)
- The system deletes the Conversation. [_public/conversations.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L110-L110)

## Business Rules

- BR-CONV-32: Rejected with "An explicit workspace scope is required" when the request scope is not a workspace context or an internal job scope [tools/public.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L717-L718)
- BR-CONV-55: Agent Action Approval can change from pending, approved to cancelled. [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488)
- BR-CONV-56: Agent External Action Record can change from in_flight to requires_review. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479)
- BR-CONV-57: Agent External Action Record can change from reserved to failed. [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1138: Rejected with "Workspace not found" when the request context is None, with state None [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1147: The condition of this rule could not be worded in business terms. [_public/conversations.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L93-L94)
- BR-GEN-1537: Rejected with "An explicit Agents workspace scope is required" when the request scope is not a workspace context or an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-1545: Rejected with "Workspace owner required" [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3151: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace setting is not a boolean value [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3679: Page number has a value limit [tools/models.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L129-L129)
- BR-GEN-3688: Raw content must be at most 5242880 [tools/models.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L131-L131)
- BR-GEN-385: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-679: Tool slot has a value limit [_public/budget.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/budget.py#L114-L114) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

## Screens

- Delete conversation dialog [chat/conversation-actions.tsx:72-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/conversation-actions.tsx#L72-L102)

## Test Scenarios

- [Test Scenarios: Grounded Conversational Assistant Chat](fn-tests--cap-2cba8aae) [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Open Questions

- +1 more in the rule catalogue [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- flow may be incomplete [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteConversation` [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [tools/models.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L129-L129) [tools/models.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L131-L131) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) |
| S3 | `delete_conversation` [chat/routes.py:582-582](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L582-L582) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [_public/agents.py:454-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/agents.py#L454-L461) |
| S5 | `_redact_run_effects_and_approvals` [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) |
| S6 | `purge_agent_runs` [_public/lifecycle.py:161-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L161-L167) |
| S7 | `purge_browser_results_in_uow` [tools/public.py:734-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L734-L738) |
| S8 | `purge_browser_results_in_uow` [tools/public.py:746-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L746-L748) [tools/public.py:750-757](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L750-L757) [_public/conversations.py:103-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L103-L109) |
| S9 | `delete_conversation_in_scope` [_public/conversations.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L110-L110) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E6 | `owner_default_scope` [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) |
| E7 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E8 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E9 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E10 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E11 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E12 | `admit` [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) |
| E13 | `admit` [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) |
| E14 | `admit` [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) |
| E15 | `purge_browser_results_in_uow` [tools/public.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L717-L718) |
| UC-CONV-07 | `deleteConversation` [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |

> Coverage: the analysed code path for this use case is incomplete.
