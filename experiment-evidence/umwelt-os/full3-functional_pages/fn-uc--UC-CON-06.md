# UC-CON-06: Delete conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-CON-06 [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Goal: Remove a conversation chosen by an authenticated user along with its related agent and browser records. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Actors: Any authenticated user [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Trigger: Any authenticated user chooses "Delete conversation" on Delete conversation dialog [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Side effects (conditional): Agent Tool Invocation, BrowserPageEvidence, BrowserReadJob, ChatTemplate [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Confidence: inferred [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

> Note: flow may be incomplete [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Preconditions

- Agent Action Approval status is one of: approved, pending. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
- Agent Action Record state is one of: in_flight, reserved. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Main Flow

1. Any authenticated user chooses Delete conversation in the Delete conversation dialog. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)
2. The system checks the conversation deletion request. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system deletes the conversation. [chat/routes.py:582-582](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L582-L582)
4. The system reads the agent activity links and the user account. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [_public/agents.py:454-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/agents.py#L454-L461)
5. The state of Agent Action Approval, Agent Action Record changes. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113)
6. The system may update the agent tool invocation. [_public/lifecycle.py:161-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L161-L167)
7. The system reads the browser read job. [tools/public.py:734-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L734-L738)
8. The system may delete or update browser page evidence, browser read jobs, and chat templates. [tools/public.py:746-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L746-L748) [tools/public.py:750-757](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L750-L757)
9. The system deletes the conversation. [_public/conversations.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L110-L110)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- An explicit workspace scope is required. [tools/public.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L717-L718)
- If the condition is not met, the system shows "Workspace owner required". [tools/public.py:719-720](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L719-L720)
- The configured multi-workspace feature flag must be a boolean. [tools/public.py:721-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L721-L722)
- Internal checks: BR-GEN-1144, BR-GEN-1560, BR-GEN-1756, BR-GEN-2255, BR-GEN-2256, BR-GEN-2457, BR-GEN-2841, BR-GEN-2907, BR-GEN-2910, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-828, BR-GEN-905 [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)

## Postconditions

- The system deletes the conversation. [chat/routes.py:582-582](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L582-L582)
- The state of Agent Action Approval, Agent Action Record changes. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113)
- The system may update the agent tool invocation. [_public/lifecycle.py:161-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L161-L167)
- The system may delete or update browser page evidence, browser read jobs, and chat templates. [tools/public.py:746-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L746-L748) [tools/public.py:750-757](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L750-L757)
- The system deletes the conversation. [_public/conversations.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L110-L110)

## Business Rules

- BR-CON-21: Rejected with "An explicit workspace scope is required" when the scope is neither a workspace context nor an internal job scope [tools/public.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L717-L718)
- BR-CON-38: Agent Action Approval can change from pending, approved to cancelled. [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488)
- BR-CON-39: Agent Action Record can change from in_flight to requires_review. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479)
- BR-CON-40: Agent Action Record can change from reserved to failed. [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the workspace context is missing [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1154: Rejected when no conversation with the given identity exists in the workspace, or skip-pinned is set and the conversation is pinned [_public/conversations.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L93-L94)
- BR-GEN-1560: Rejected with "An explicit Agents workspace scope is required" when the scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3121: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace enabled flag is not a boolean [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3680: Browser page evidence page number has a value limit [tools/models.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L129-L129)
- BR-GEN-3688: Browser page evidence raw content must be at most 5242880 [tools/models.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L131-L131)
- BR-GEN-374: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-667: Browser job tool slot has a value limit [_public/budget.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/budget.py#L114-L114) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

## Screens

- Delete conversation dialog [chat/conversation-actions.tsx:72-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/conversation-actions.tsx#L72-L102)

## Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458)

## Open Questions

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
| E1 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| E2 | `purge_browser_results_in_uow` [tools/public.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L717-L718) |
| E3 | `purge_browser_results_in_uow` [tools/public.py:719-720](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L719-L720) |
| E4 | `purge_browser_results_in_uow` [tools/public.py:721-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L721-L722) |
| UC-CON-06 | `deleteConversation` [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |

> Coverage: the analysed code path for this use case is incomplete.
