# UC-AUT-17: Set agent browser access grant for a connected web source

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT-17 [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
- Goal: The system creates/updates Agent Browser Access Grant. [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
- Actors: External client [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
- Trigger: PUT /api/v1/connectors/sources/{source_id}/agent-browser-grant [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
- Confidence: inferred [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)

## Main Flow

1. The external client sends a request to set the agent browser access grant for a connected source. [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
2. The system checks that the identifiers in the request have the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that a valid workspace ID is provided. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
5. The system checks that a positive actor ID is provided. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
6. The system checks that a session digest is included in the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
7. The system reads the sign-in session and the user account of the actor. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
8. The system checks the request contents and the actor's role in the workspace. [service/schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L253-L253) [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252)
9. The system creates or updates the agent browser access grant for the source. [service/scope.py:604-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L604-L616) [service/scope.py:618-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L618-L626)

## Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- If the condition is not met, the system shows "Exact actor session must belong to the initial account set". [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Browser grant owner is unavailable". [service/scope.py:559-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L559-L560)
- If the condition is not met, the system shows "Locked source snapshot generation mismatch". [service/config.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/config.py#L297-L298)
- If the condition is not met, the system shows "Active configured web source is unavailable". [service/scope.py:572-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L572-L579)
- If the condition is not met, the system shows "Browser grant source or connector revision conflict". [service/scope.py:580-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L580-L586)
- If the condition is not met, the system shows "Web source URL is unavailable". [service/scope.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L361-L362)
- If the condition is not met, the system shows "Browser grant requires an unambiguous credential-free HTTPS source URL". [service/scope.py:366-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L366-L381)
- If the condition is not met, the system shows "Browser grant revision conflict". [service/scope.py:600-602](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L600-L602)
- Internal checks: BR-GEN-1199, BR-GEN-1292, BR-GEN-1394, BR-GEN-1451, BR-GEN-1756, BR-GEN-2113, BR-GEN-2254, BR-GEN-2457, BR-GEN-2907, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3135, BR-GEN-3138, BR-GEN-3225, BR-GEN-828, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915 [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)

## Postconditions

- The system creates or updates the agent browser access grant for the source. [service/scope.py:604-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L604-L616) [service/scope.py:618-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L618-L626)

## Business Rules

- BR-AUT-130: Rejected with "Browser grant owner is unavailable" when the owner differs from the connector actor [service/scope.py:559-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L559-L560)
- BR-AUT-159: Rejected with "Active configured web source is unavailable" when the source or the source view is missing, the source is not active, the source view type is not web, or the configuration is missing [service/scope.py:572-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L572-L579)
- BR-AUT-163: Rejected with "Browser grant source or connector revision conflict" when the expected revision is not an integer or is negative, or the grant's expected source generation differs from the source's generation, or the grant's expected connector revision differs from the configuration's expected revision [service/scope.py:580-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L580-L586)
- BR-AUT-69: Rejected with "Browser grant revision conflict" when the current revision differs from the expected revision [service/scope.py:600-602](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L600-L602)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2824: Rejected with "Browser grant requires an unambiguous credential-free HTTPS source URL" [service/scope.py:366-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L366-L381)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2843: Rejected with "Workspace owner required" when the scope role is neither owner nor admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-2994: Rejected with "Locked source snapshot generation mismatch" when the source generation differs from the source fence generation [service/config.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/config.py#L297-L298)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3174: Rejected with "Web source URL is unavailable" when the configured source URL is not text [service/scope.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L361-L362)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-361: Max depth has a value limit [service/schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L253-L253)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-374: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-631: Packaged collection wake timeout is out of range [service/schemas.py:254-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L254-L254) [service/packaged.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L266-L267)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-728: Youtube channel id must match the required format [service/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L262-L262) [sources/provider-scope.tsx:340-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-scope.tsx#L340-L340)
- BR-GEN-730: Youtube channels may contain at least 1 items [service/schemas.py:263-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L263-L263)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and Event Intelligence](fn-tests--cap-5fb87755) [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)

## Traceability

| Item | Code |
|---|---|
| S1 | — [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) |
| S3 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| S4 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| S5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| S6 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S7 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S8 | — [service/schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L253-L253) [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [service/schemas.py:254-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L254-L254) [service/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L262-L262) [service/schemas.py:263-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L263-L263) |
| S9 | `update_agent_browser_grant_in_uow` [service/scope.py:604-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L604-L616) [service/scope.py:618-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L618-L626) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E6 | `_owner_access` [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108) |
| E7 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E8 | `update_agent_browser_grant_in_uow` [service/scope.py:559-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L559-L560) |
| E9 | `get_connector_configuration` [service/config.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/config.py#L297-L298) |
| E10 | `update_agent_browser_grant_in_uow` [service/scope.py:572-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L572-L579) |
| E11 | `update_agent_browser_grant_in_uow` [service/scope.py:580-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L580-L586) |
| E12 | `_agent_browser_scope_url` [service/scope.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L361-L362) |
| E13 | `_agent_browser_scope_url` [service/scope.py:366-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L366-L381) |
| E14 | `update_agent_browser_grant_in_uow` [service/scope.py:600-602](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L600-L602) |
| UC-AUT-17 | `update_agent_browser_grant` [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) |
