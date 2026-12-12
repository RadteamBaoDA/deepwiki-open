# Workspace membership and invitation sharing

## What It Is For

Workspace membership and invitation sharing lets an owner bring other people into a shared workspace. An owner can send invitations, review the invitations still pending, and revoke any invitation that should no longer stand. [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) Each invitation is created as its own record, so the owner has a clear list of who has been asked to join. [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) When invitations are listed, the number of entries returned is kept between one and one hundred per request. [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) Inviting someone requires a valid email address of three to 320 characters, and the email must pass its verification check. [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159) [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) An invited person signs in through Google, and if validation or availability checks fail, they receive a safe failure response instead of access. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) Renaming the workspace updates its name, so the shared space can carry a label that reflects its current purpose. [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) External clients see only the workspaces available to them, and they reach workspace content only after their identity and membership are validated. [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187) [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) The records do not describe what permissions a member receives, so that detail remains open. [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-OWN-07 | [Revoke a workspace invitation](fn-uc--UC-OWN-07) | command | External client [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) |
| UC-OWN-09 | DELETE /api/v1/workspaces/{workspace_id}/members/{user id} Account Owner | command | External client [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) |
| UC-OWN-03 | GET /api/v1/auth/google/callback WorkspaceInvitation | command | External client [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-OWN-04 | GET /api/v1/auth/google/status Account Owner | command | External client [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| UC-OWN-14 | GET /api/v1/auth/setup-status Account Owner | command | External client [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-08 | List chat templates for an external client | command | External client [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) |
| UC-OWN-10 | Read agent run activity for a conversation | command | External client [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) |
| UC-OWN-02 | [GET /api/v1/realtime/snapshot Account Owner](fn-uc--UC-OWN-02) | command | External client [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) |
| UC-OWN-18 | List workspaces for an external client | command | External client [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187) |
| UC-OWN-06 | [List workspace invitations](fn-uc--UC-OWN-06) | command | External client [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) |
| UC-OWN-17 | [Rename workspace](fn-uc--UC-OWN-17) | command | External client [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| UC-OWN-05 | [POST /api/v1/workspaces/{workspace_id}/invitations WorkspaceInvitation](fn-uc--UC-OWN-05) | command | External client [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
| UC-OWN-11 | [Record live map terms review](fn-uc--UC-OWN-11) | command | External client [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
| UC-OWN-12 | Share document | command | Any authenticated user [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) |
| UC-OWN-13 | Delete document | command | Any authenticated user [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) |
| UC-OWN-01 | [Create owner Account Owner](fn-uc--UC-OWN-01) | command | Any authenticated user [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
| UC-OWN-15 | submit response input Account Owner | command | Any authenticated user [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) |
| UC-OWN-16 | [Accept workspace invitation](fn-uc--UC-OWN-16) | command | Any authenticated user [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |
| UC-OWN-20 | View/Search Owner | query | Any authenticated user [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) |
| UC-OWN-19 | View/Search Owner | query | Any authenticated user [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900) |

### UC-OWN-09: DELETE /api/v1/workspaces/{workspace_id}/members/{user id} Account Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-09 [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282)
- Goal: The system checks that the request does not break this rule: Invalid workspace revision. [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282)
- Actors: External client [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282)
- Trigger: DELETE /api/v1/workspaces/{workspace_id}/members/{user id} [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282)
- Confidence: inferred [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282)

#### Preconditions

- Requires account write. [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282)

#### Main Flow

1. External client calls DELETE /api/v1/workspaces/{workspace_id}/members/{user id}. [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282)
2. The system checks the entered data (Id must match the required format). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Member not found. [workspaces/public.py:588-589](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L588-L589)
4. The system checks that the request does not break this rule: Workspace owner cannot be removed. [workspaces/public.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L590-L591)
5. The system checks that the supplied workspace revision is a valid positive whole number. [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Actor must be included in the initial account lock set". [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- The system returns "Workspace not found" when the workspace does not exist. [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- The system returns "Workspace not found" when the acting user has no membership in the workspace. [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- If the condition is not met, the system shows "Member not found". [workspaces/access.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L95-L96)
- The system returns "Workspace revision is required" when no expected workspace revision is supplied. [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- The system returns "Workspace revision changed" when the expected revision does not match the current workspace revision. [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- If the condition is not met, the system shows "Member not found". [workspaces/public.py:588-589](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L588-L589)
- If the condition is not met, the system shows "Workspace owner cannot be removed". [workspaces/public.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L590-L591)
- The system returns "Invalid workspace revision" when the supplied revision is not a positive whole number. [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-1383: Rejected with "Workspace revision changed" when the expected revision differs from the actual revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- BR-GEN-1384: Rejected with "Workspace revision is required" when the expected revision is None [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3255: Rejected with "Workspace not found" when the workspace is missing (state: None) [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-911: Rejected with "Actor must be included in the initial account lock set" when the acting user ID is present and is not among the permitted IDs; states: None [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-OWN-36: Rejected with "Workspace not found" when the actor is missing; states: None [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88)
- BR-OWN-64: Rejected with "Invalid workspace revision" when the identifier is not made only of ASCII digits or its numeric value is less than 1 [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79)
- BR-OWN-91: Rejected with "Member not found" [workspaces/public.py:588-589](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L588-L589)
- BR-OWN-93: Rejected with "Workspace owner cannot be removed" [workspaces/public.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L590-L591)
- BR-OWN-94: Rejected with "Member not found" when the target user identifier is not None and is not among the memberships; roles=member [workspaces/access.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L95-L96)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282)



### UC-OWN-03: GET /api/v1/auth/google/callback WorkspaceInvitation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-03 [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Goal: Let an external client finish Google sign-in and reach an authenticated account, or receive a safe failure response when validation or availability checks fail. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Actors: External client [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Trigger: GET /api/v1/auth/google/callback [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Confidence: inferred [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

#### Preconditions

- Requires get auth redis. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

#### Main Flow

1. An external client sends the Google sign-in callback request. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
2. The system checks that the Google email is verified and that the subject is at most 255 characters long. [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025)
3. The system checks that the sign-in transaction is valid, its purpose is login, link, or invitation, its binding matches the request, and Google is configured. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
4. The system checks that the Google user information is valid. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
5. The system checks that the account email can be normalized into a valid email identifier. [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Authentication is temporarily unavailable". [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- The request is refused with "Invitation is no longer available" when the invitation is no longer live. [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529)
- If the condition is not met, the system shows "invariant violated: row must not be None". [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1974: Rejected with "Invitation is no longer available" when the invitation is not live for the supplied row and digest [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529)
- BR-GEN-2794: Rejected with "invariant violated: row must not be None" when the session or membership record cannot be found [dashboard/briefs.py:1412-1413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1412-L1413) [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531)
- BR-GEN-611: Google authorization state is invalid [connectors/oauth_routes.py:578-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L578-L579) [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005)
- BR-OWN-06: Email verified must pass its custom check [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026)
- BR-OWN-21: Sub must be at most 255 characters long [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025)
- BR-OWN-59: Rejected when the account email cannot be normalized [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
- BR-OWN-89: Rejected when the stored value does not exist [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871)
- BR-OWN-92: Rejected when the target email does not match the email supplied in the Google sign-in callback [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853)
- BR-OWN-95: Rejected when the transaction is not a valid record, the purpose is not allowed, the binding is missing or mismatched, or Google is not configured [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
- BR-OWN-97: Rejected with "Authentication is temporarily unavailable" when a Redis error or timeout error is raised while taking OAuth state; states unavailable [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)



### UC-OWN-04: GET /api/v1/auth/google/status Account Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-04 [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)
- Goal: The system checks that the request does not break this rule: Authentication required. [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)
- Actors: External client [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)
- Trigger: GET /api/v1/auth/google/status [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)
- Confidence: inferred [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)

#### Main Flow

1. External client calls GET /api/v1/auth/google/status. [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)
2. The system checks that the request carries a session token. [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
3. The system checks that the request does not break this rule: Authentication required. [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
4. The system checks that the request does not break this rule: Authentication required. [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Authentication required". [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- If the condition is not met, the system shows "Authentication required". [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- If the condition is not met, the system shows "Authentication required". [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2403: Rejected with "Authentication required" when the token is missing [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- BR-GEN-2425: Rejected with "Authentication required" when the time elapsed since the last seen time is greater than the idle period in hours; state idle [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2773: Rejected with "Authentication required" when no matching record exists, or the record's expiry time is at or before the current time (state: None) [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-901: Rejected with "Authentication required" when the account is None, in state None [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)



### UC-OWN-14: GET /api/v1/auth/setup-status Account Owner

#### Summary

- Id: UC-OWN-14 [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
- Goal: The system checks the entered data (Id must match the required format; Terms version must match the required format). [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
- Actors: External client [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
- Trigger: GET /api/v1/auth/setup-status [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
- Confidence: confirmed [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)

#### Main Flow

1. External client calls GET /api/v1/auth/setup-status. [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
2. The system checks that the identifier and the terms version match their required formats. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)

#### Business Rules

- BR-ACC-75: A calculation applies when the state is complete or completed, with the completion time set to the current UTC time, for each operation listed in its scope and for the onboarding step save operation. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3611: A calculation applies to the retention settings of the lifecycle settings controller, to the onboarding step save operation, and to each operation listed in its scope. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-635: Terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GOA-02: Citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-MEMO-40: A calculation applies to each operation listed in its scope. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)
- BR-OTH-291: A calculation applies to the Live Map credential put operation and to each operation listed in its scope. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-REP-151: A calculation applies when the state is active for each operation listed in its scope. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)



### UC-OWN-08: List chat templates for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-08 [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
- Goal: An external client retrieves the chat templates available in its workspace after its identity and membership have been validated. [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
- Actors: External client [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
- Trigger: GET /api/v1/chat/templates [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
- Confidence: inferred [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)

#### Main Flow

1. An external client requests the list of chat templates. [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
2. The system checks that the identifier in the request matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the requesting user is identified by a positive actor ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that the membership revision is a positive number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1138: Rejected with "Workspace not found" when the request context is None, with state None [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)



### UC-OWN-10: Read agent run activity for a conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-10 [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
- Goal: The system checks that the request does not break this rule: Conversation not found. [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
- Actors: External client [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
- Trigger: GET /api/v1/conversations/{Conversation}/agent-runs/{run_id}/activity [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
- Confidence: inferred [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)

#### Main Flow

1. An external client requests the activity of an agent run within a conversation. [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
2. The system checks that the identifiers in the request match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the actor ID is a positive ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: Workspace owner required. [chat/routes.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L336-L337)
5. The system checks that the request does not break this rule: Conversation not found. [chat/routes.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L344-L345)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- The request fails with "Workspace not found" when no workspace context can be resolved for the account. [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "Workspace owner required". [chat/routes.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L336-L337)
- The request fails with "Conversation not found" when no matching conversation exists in the workspace. [chat/routes.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L344-L345)
- If the condition is not met, the system shows "This temporary conversation has expired". [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1138: Rejected with "Workspace not found" when the request context is None, with state None [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1152: Rejected with "Conversation not found" when the conversation is None, with state None [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) [chat/routes.py:917-918](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L917-L918)
- BR-GEN-1154: Rejected with "This temporary conversation has expired" when the conversation is ephemeral and its expiry time is None or is at or before the current time (states None, expired) [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)



### UC-OWN-18: List workspaces for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-18 [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)
- Goal: An external client obtains the list of workspaces available to it. [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)
- Actors: External client [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)
- Trigger: GET /api/v1/workspaces [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)
- Confidence: inferred [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)

#### Preconditions

- Requires account. [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)

#### Main Flow

1. The external client requests the list of workspaces. [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OWN-12: Share document

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-12 [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
- Goal: The system checks that the request does not break this rule: response.ok. [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
- Actors: Any authenticated user [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
- Trigger: Any authenticated user chooses "Share" on Share document [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
- Confidence: inferred [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)

#### Main Flow

1. The authenticated user chooses Share on the Share document screen. [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The request is refused unless the acting user is included in the initial account lock set. [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- If the workspace does not exist, the request fails with "Workspace not found". [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- If the condition is not met, the system shows "Member not found". [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126)
- If no workspace revision is supplied, the request fails with "Workspace revision is required". [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- If the supplied workspace revision no longer matches the current revision, the request fails with "Workspace revision changed". [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- If no matching share exists, the request fails with "Share not found". [workspaces/public.py:1016-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L1016-L1017)
- If the supplied workspace revision is not a positive whole number, the request fails with "Invalid workspace revision". [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79)

#### Business Rules

- BR-GEN-1383: Rejected with "Workspace revision changed" when the expected revision differs from the actual revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- BR-GEN-1384: Rejected with "Workspace revision is required" when the expected revision is None [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3086: Rejected with "Member not found" [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126)
- BR-GEN-3255: Rejected with "Workspace not found" when the workspace is missing (state: None) [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-911: Rejected with "Actor must be included in the initial account lock set" when the acting user ID is present and is not among the permitted IDs; states: None [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-OWN-64: Rejected with "Invalid workspace revision" when the identifier is not made only of ASCII digits or its numeric value is less than 1 [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79)
- BR-OWN-82: Rejected with "Share not found" when the document record cannot be found [workspaces/public.py:1016-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L1016-L1017)

#### Screens

- Share document [knowledge/document-sharing.tsx:128-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L128-L173)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)



### UC-OWN-13: Delete document

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-13 [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
- Goal: The system checks that the request does not break this rule: response.ok. [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
- Actors: Any authenticated user [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
- Trigger: Any authenticated user chooses "Delete document" on Document detail [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
- Confidence: inferred [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)

#### Main Flow

1. The user chooses Delete document on the Document detail screen. [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the deletion response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The request is refused with "Actor must be included in the initial account lock set" when the acting user is missing from the account lock set. [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- The request fails with "Workspace not found" when the workspace does not exist. [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- If the condition is not met, the system shows "Member not found". [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126)
- The request fails with "Workspace revision is required" when no expected workspace revision is supplied. [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- The request fails with "Workspace revision changed" when the expected workspace revision differs from the current revision. [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- The request fails with "Share not found" when no matching share exists. [workspaces/public.py:1016-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L1016-L1017)
- The request fails with "Invalid workspace revision" when the supplied revision is not a positive whole number. [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79)

#### Business Rules

- BR-GEN-1383: Rejected with "Workspace revision changed" when the expected revision differs from the actual revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- BR-GEN-1384: Rejected with "Workspace revision is required" when the expected revision is None [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3086: Rejected with "Member not found" [workspaces/access.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L125-L126)
- BR-GEN-3255: Rejected with "Workspace not found" when the workspace is missing (state: None) [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-911: Rejected with "Actor must be included in the initial account lock set" when the acting user ID is present and is not among the permitted IDs; states: None [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-OWN-64: Rejected with "Invalid workspace revision" when the identifier is not made only of ASCII digits or its numeric value is less than 1 [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79)
- BR-OWN-82: Rejected with "Share not found" when the document record cannot be found [workspaces/public.py:1016-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L1016-L1017)

#### Screens

- Document detail [knowledge/document-detail.tsx:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L60-L60)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919)



### UC-OWN-15: submit response input Account Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-15 [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
- Goal: The system validates the request. [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
- Actors: Any authenticated user [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
- Trigger: Any authenticated user submits Use chat session commands handle submit input [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
- Confidence: inferred [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)

#### Main Flow

1. Any authenticated user submits Use chat session commands handle submit input. [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the response reports success before it returns the body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the answer is at most 2000 characters long and the request id is at most 64 characters long. [chat/schemas.py:869-869](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L869-L869) [chat/schemas.py:868-868](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L868-L868)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor ID is not a positive integer, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the email identifier is longer than 320 characters, does not contain exactly one @, or contains whitespace, the system rejects it with "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If no workspace context is found for the account, the system rejects the request with "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1138: Rejected with "Workspace not found" when the request context is None, with state None [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-01: Invalid_answer [chat/schemas.py:869-869](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L869-L869) [chat/user_input.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L112-L112)
- BR-OWN-18: Request id must be at most 64 characters long [chat/schemas.py:868-868](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L868-L868)

#### Screens

- Use chat session commands handle submit input [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)



### UC-OWN-20: View/Search Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-20 [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
- Goal: not stated [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
- Actors: Any authenticated user [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
- Trigger: Any authenticated user starts "View/Search Owner" on the screen [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
- Confidence: inferred [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

> Note: +16 more in the rule catalogue [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

#### Preconditions

- Requires account. [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

#### Main Flow

1. Any authenticated user starts "View/Search Owner" on the screen. [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
2. The system validates the request. [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306)
3. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system validates the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
5. The system reads Replay Position. [realtime/service.py:990-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L990-L997)
6. The system checks that the request does not break this rule: Replay cursor is invalid. [realtime/routes.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L717-L718)
7. The system checks that the request does not break this rule: Replay cursor is ahead of the current stream. [realtime/routes.py:720-721](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L720-L721)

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
- If the condition is not met, the request is rejected (http exception). [realtime/routes.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L397-L398)
- If the condition is not met, the request is rejected (http exception). [realtime/routes.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L400-L401)
- If the condition is not met, the system shows "Workspace not found". [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1109: Rejected with "asyncio reported process exit without a return code" when no response code is present [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1138: Rejected with "Workspace not found" when the request context is None, with state None [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-118: Cursor must be between 1 and 512 characters long [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332) [news/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L103-L103)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-OWN-19: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306)
- BR-OWN-24: Rejected when the attempt is the current attempt [core/realtime-connection.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L58-L58)
- BR-OWN-25: Rejected when the event is a valid graph event [core/realtime-events.ts:334-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L334-L334)
- BR-OWN-26: Rejected when the event is a valid index event [core/realtime-events.ts:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L330-L330)
- BR-OWN-27: Rejected when the event is a valid source knowledge event [core/realtime-events.ts:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L346-L346)
- BR-OWN-28: Rejected when the event is a valid timeline collection event [core/realtime-events.ts:342-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L342-L342)
- BR-OWN-29: Rejected when the value is not a valid timeline event [core/realtime-events.ts:338-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L338-L338)
- BR-OWN-30: Rejected when the value is missing, is not an object, or has a schema version other than 1 [core/realtime-events.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-events.ts#L52-L52)
- BR-OWN-45: Rejected with "Authentication required" when the current value is None while the state is None [realtime/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L392-L393)
- BR-OWN-46: Rejected when the current ID differs from 1 (code workspace_required) [realtime/routes.py:397-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L397-L398)
- BR-OWN-53: Rejected with "Realtime replay storage unavailable" when the replay head sequence is negative or at or above the maximum replay sequence, or the floor sequence is not between 1 and the head sequence plus 1, while the state is unavailable [realtime/service.py:1000-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L1000-L1005)
- BR-OWN-54: The condition of this rule could not be worded in business terms. (code workspace_selection_conflict) [realtime/routes.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L400-L401)
- BR-OWN-55: Rejected with "Replay cursor is ahead of the current stream" when the initial epoch equals the head epoch and the initial sequence is greater than the head sequence [realtime/routes.py:720-721](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L720-L721)
- BR-OWN-57: Rejected with "Replay cursor is too long" when the cursor value is longer than the maximum allowed cursor length [realtime/service.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L315-L316)
- BR-OWN-58: Rejected with "Replay cursor is malformed" [realtime/service.py:318-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L318-L319)
- BR-OWN-67: Rejected with "Authentication required" when the account is not an account-read record [realtime/routes.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L385-L386)
- BR-OWN-73: Rejected with "Replay cursor is invalid" when parsing the selected cursor fails with a value error [realtime/routes.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L717-L718)
- BR-OWN-74: Rejected with "Replay cursor is ahead of the current stream" when the position's epoch equals the head's epoch and the position's sequence is greater than the head's sequence [realtime/routes.py:584-587](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L584-L587)
- BR-OWN-79: Rejected with "Authentication required" [core/realtime-connection.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L59-L59)
- BR-OWN-87: Rejected with "Replay cursor sequence is too large" when the sequence exceeds the maximum replay sequence [realtime/service.py:325-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L325-L326)
- BR-OWN-90: Rejected with "Replay cursor epoch is not canonical" [realtime/service.py:322-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L322-L323)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

#### Open Questions

- +16 more in the rule catalogue [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)



### UC-OWN-19: View/Search Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OWN-19 [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
- Goal: not stated [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
- Actors: Any authenticated user [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
- Trigger: Any authenticated user starts "View/Search Owner" on Share document [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
- Confidence: inferred [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)

#### Preconditions

- Requires account. [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)

#### Main Flow

1. Any authenticated user opens Share document and chooses "['Share', 'list workspace members']". [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads WorkspaceMembership. [workspaces/public.py:418-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L418-L422)
6. The system calculates size (min(max(limit, 1), 100)). [workspaces/public.py:421-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L421-L421)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace not found". [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371)
- If the condition is not met, the system shows "Resource not found". [workspaces/public.py:883-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L883-L884)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-335: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-OWN-75: Rejected with "Resource not found" when the projection is missing or not marked available, and the state is None [workspaces/public.py:883-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L883-L884)
- BR-OWN-83: Rejected with "Workspace not found" when the scope is missing [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369) [workspaces/public.py:865-866](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L865-L866)
- BR-OWN-99: The condition of this rule could not be worded in business terms. [workspaces/public.py:387-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L387-L387) [workspaces/public.py:421-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L421-L421)

#### Screens

- Share document [knowledge/document-sharing.tsx:128-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L128-L173)

#### Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)



## Screens

| Screen | Route |
|---|---|
| Share document [knowledge/document-sharing.tsx:128-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L128-L173) | — |
| Invite accept [invite/invite-accept.tsx:91-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L91-L115) | — |
| Use chat session commands handle submit input  | — |

## Data

- Google Account Link [auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100)
- Account Owner [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- Replay Position [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- Workspace 
- WorkspaceInvitation 
- WorkspaceMembership 

## Rules

The business rules of this feature are listed in [Business Rules: Workspace membership and invitation sharing](fn-rules--cap-9056fbe1) [chat/schemas.py:869-869](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L869-L869) [chat/user_input.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L112-L112).

## Traceability

| Use case | Code |
|---|---|
| UC-OWN-07 | `invitation_revoke` [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) |
| UC-OWN-09 | `member_remove` [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) |
| UC-OWN-03 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-OWN-04 | `google_status` [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| UC-OWN-14 | `setup_status` [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-08 | `list_chat_templates` [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) |
| UC-OWN-10 | `read_agent_activity` [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) |
| UC-OWN-02 | `get_snapshot` [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) |
| UC-OWN-18 | `workspace_list` [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187) |
| UC-OWN-06 | `invitation_list` [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) |
| UC-OWN-17 | `workspace_edit` [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| UC-OWN-05 | `invitation_create` [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
| UC-OWN-11 | `review_live_terms` [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
| UC-OWN-12 | `revokeShare` [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) |
| UC-OWN-13 | `revokeShare` [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) |
| UC-OWN-01 | `SetupPage` [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
| UC-OWN-15 | `submitResponseInput` [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) |
| UC-OWN-16 | `useInviteRequests` [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |
| UC-OWN-20 | — [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) |
| UC-OWN-19 | — [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900) |
