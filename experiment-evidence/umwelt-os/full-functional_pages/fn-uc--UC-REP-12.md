# UC-REP-12: Disconnect Reddit account

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-REP-12 [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)
- Goal: Let an authenticated user revoke the Reddit connector authorization so that the Reddit connection is removed. [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)
- Actors: Any authenticated user [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)
- Trigger: Any authenticated user chooses "Disconnect Reddit" on Reddit connect [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)
- Side effects (conditional): Replay Position, ReplayRecord [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)
- Confidence: inferred [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)

> Note: +23 more in the rule catalogue [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)

## Preconditions

- Requires account write, workspace write. [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)

## Main Flow

1. Any authenticated user chooses Disconnect Reddit on the Reddit connect screen. [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)
2. The system checks that the request does not break this rule: is stale(); response.ok; Expected token revision must be at least 1; Account id must be at least 1; A session digest is required; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the Reddit connector authorization grant. [connectors/reddit_oauth_routes.py:764-766](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L764-L766)
4. ConnectorOAuthGrant changes from to revocation_pending. [connectors/reddit_oauth_routes.py:766-766](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L766-L766)
5. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update replay positions and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
7. ConnectorOAuthGrant changes from revocation_pending to reconciliation_required. [connectors/reddit_oauth_routes.py:782-782](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L782-L782)
8. The system reads the user's login session. [connectors/reddit_oauth_routes.py:387-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L387-L396)
9. ConnectorOAuthGrant changes from revocation_pending to revoked. [connectors/reddit_oauth_routes.py:805-805](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L805-L805)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Reddit connector authorization is unavailable". [connectors/reddit_oauth_routes.py:130-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L130-L144)
- A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/reddit_oauth_routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L355-L356)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- A valid workspace and positive revisions are required. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- A positive actor ID is required. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- Source identity and generation must be supplied together. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- A valid source ID and positive generation are required. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- Authentication required. [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

## Postconditions

- The system updates the Reddit connector authorization grant. [connectors/reddit_oauth_routes.py:764-766](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L764-L766)
- ConnectorOAuthGrant changes from to revocation_pending. [connectors/reddit_oauth_routes.py:766-766](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L766-L766)
- The system may create, delete, or update replay positions and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
- ConnectorOAuthGrant changes from revocation_pending to reconciliation_required. [connectors/reddit_oauth_routes.py:782-782](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L782-L782)
- ConnectorOAuthGrant changes from revocation_pending to revoked. [connectors/reddit_oauth_routes.py:805-805](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L805-L805)

## Business Rules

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
- BR-GEN-187: Expected token revision must be at least 1 [connectors/oauth_routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L77-L77) [connectors/reddit_oauth_routes.py:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L69-L69)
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
- BR-REP-123: Rejected with "Reddit credential changed during disconnect" when the grant is None, its provider is not reddit, or its state is not revocation_pending [connectors/reddit_oauth_routes.py:796-804](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L796-L804)
- BR-REP-127: Rejected with "Reddit credential changed; reload before disconnecting" [connectors/reddit_oauth_routes.py:748-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L748-L761)
- BR-REP-144: ConnectorOAuthGrant can change from any state to revocation_pending. [connectors/oauth_routes.py:1053-1053](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L1053-L1053)
- BR-REP-145: ConnectorOAuthGrant can change from revocation_pending to reconciliation_required. [connectors/oauth_routes.py:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L1075-L1075)
- BR-REP-146: ConnectorOAuthGrant can change from revocation_pending to revoked. [connectors/oauth_routes.py:1098-1098](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L1098-L1098)
- BR-REP-148: grant can change from revocation_pending to reconciliation_required. [connectors/oauth_routes.py:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L1075-L1075)
- BR-REP-149: grant can change from revocation_pending to revocation_pending. [connectors/oauth_routes.py:1053-1053](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L1053-L1053)
- BR-REP-150: grant can change from revocation_pending to revoked. [connectors/oauth_routes.py:1098-1098](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L1098-L1098)
- BR-REP-49: Rejected with "Owner session expired during authorization" when the current value is None, or the state is one of None, expired, or owner, and the role is owner [_harness/tools.py:774-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L774-L780)
- BR-REP-69: Rejected with "Owner session expired before tool publication" [_harness/tools.py:774-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L774-L780)
- BR-REP-71: Rejected with "Owner session changed during authorization" when the session cookie is missing or its digest does not match the stored session hash while the owner is acting [connectors/oauth_routes.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L275-L276)
- BR-REP-75: Rejected with "Reddit credential requires operator reconciliation" when the refresh token is not text, or is empty [connectors/reddit_oauth_routes.py:718-723](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L718-L723)
- BR-REP-78: Rejected with "Owner session changed during authorization" when the token is missing or does not match the owner's token hash, with the state owner and the role owner [connectors/oauth_routes.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L275-L276)
- BR-REP-81: Rejected when the payload for disconnecting the Reddit OAuth connector grant is not a dictionary (code reddit_oauth_cipher_binding_invalid) [connectors/reddit_oauth_routes.py:113-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L113-L114)
- BR-REP-93: Rejected with "Owner session expired during authorization" [_harness/tools.py:774-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/tools.py#L774-L780)

## Screens

- Reddit connect [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)

## Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-323e93ee) [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)

## Open Questions

- +23 more in the rule catalogue [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)

## Traceability

| Item | Code |
|---|---|
| S1 | `disconnectRedditOAuth` [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [connectors/reddit_oauth_routes.py:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L69-L69) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) |
| S3 | `disconnect_reddit_source` [connectors/reddit_oauth_routes.py:764-766](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L764-L766) |
| S4 | — [connectors/reddit_oauth_routes.py:766-766](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L766-L766) |
| S5 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S6 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| S7 | — [connectors/reddit_oauth_routes.py:782-782](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L782-L782) |
| S8 | `_require_session` [connectors/reddit_oauth_routes.py:387-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L387-L396) |
| S9 | — [connectors/reddit_oauth_routes.py:805-805](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L805-L805) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `_configured` [connectors/reddit_oauth_routes.py:130-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L130-L144) |
| E3 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E4 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E8 | `lock_owner_management` [connectors/reddit_oauth_routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L355-L356) |
| E9 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E10 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E11 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E12 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E13 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E14 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E15 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| UC-REP-12 | `disconnectRedditOAuth` [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840) |
