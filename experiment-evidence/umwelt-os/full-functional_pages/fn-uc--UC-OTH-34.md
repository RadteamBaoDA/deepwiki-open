# UC-OTH-34: Set agent browser access grant for a web source

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-34 [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
- Goal: The system creates/updates Agent Browser Access Grant. [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
- Actors: External client [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
- Trigger: PUT /api/v1/connectors/sources/{source_id}/agent-browser-grant [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
- Confidence: inferred [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)

> Note: +4 more in the rule catalogue [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)

## Main Flow

1. An external client sends a request to set the agent browser access grant for a connector source. [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)
2. The system checks that the source ID matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system requires a valid workspace ID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
5. The system requires a positive actor ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
6. The system requires an account ID of at least 1 and a session digest. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
7. The system creates or updates the agent browser access grant. [service/scope.py:604-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L604-L616) [service/scope.py:618-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L618-L626)

## Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the system shows "Browser grant owner is unavailable". [service/scope.py:559-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L559-L560)
- If the condition is not met, the system shows "Active configured web source is unavailable". [service/scope.py:572-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L572-L579)

## Postconditions

- The system creates or updates the agent browser access grant. [service/scope.py:604-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L604-L616) [service/scope.py:618-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L618-L626)

## Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2845: Rejected with "Browser grant requires an unambiguous credential-free HTTPS source URL" when the scheme is not https, or the URL has credentials, a query, a fragment, a bad port, dot segments, or encoded separators [service/scope.py:366-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L366-L381)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2862: Rejected with "Workspace owner required" when the caller's scope role is not owner or admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3202: Rejected with "Web source URL is unavailable" when the value is not text and the state is unavailable [service/scope.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L361-L362)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OTH-186: Rejected with "Browser grant owner is unavailable" when the record owner differs from the connector actor [service/scope.py:559-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L559-L560)
- BR-OTH-237: Rejected with "Active configured web source is unavailable" [service/scope.py:572-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L572-L579)
- BR-OTH-250: Rejected with "Browser grant source or connector revision conflict" when the expected revision is not a whole number or is negative, the grant's expected source generation differs from the source's current generation, or the grant's expected connector revision differs from the configuration's expected revision [service/scope.py:580-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L580-L586)
- BR-OTH-80: Rejected with "Browser grant revision conflict" when the current revision differs from the expected revision [service/scope.py:600-602](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L600-L602)

## Test Scenarios

- [Test Scenarios: Personal knowledge and data collection platform](fn-tests--cap-d0941e68) [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)

## Open Questions

- +4 more in the rule catalogue [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454)

## Traceability

| Item | Code |
|---|---|
| S1 | — [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) |
| S3 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| S4 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| S5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| S6 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S7 | `update_agent_browser_grant_in_uow` [service/scope.py:604-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L604-L616) [service/scope.py:618-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L618-L626) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E6 | `_owner_access` [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108) |
| E7 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E8 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E9 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E10 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E11 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E12 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E13 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E14 | `update_agent_browser_grant_in_uow` [service/scope.py:559-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L559-L560) |
| E15 | `update_agent_browser_grant_in_uow` [service/scope.py:572-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L572-L579) |
| UC-OTH-34 | `update_agent_browser_grant` [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) |
