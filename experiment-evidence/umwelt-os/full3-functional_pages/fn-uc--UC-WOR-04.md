# UC-WOR-04: Create workspace invitation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-WOR-04 [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
- Goal: The system creates WorkspaceInvitation. [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
- Actors: External client [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
- Trigger: POST /api/v1/workspaces/{workspace_id}/invitations [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
- Confidence: inferred [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)

## Preconditions

- Requires account write. [workspaces/routes.py:243-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L243-L243)

## Main Flow

1. The external client submits a request to create an invitation for the given workspace. [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
2. The system checks that the workspace id matches the required format, that the email is between 3 and 320 characters long, and that the expected revision is at most 9007199254740991. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159)
3. The system checks the request content, including the invitation email and the expected revision. [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159) [workspaces/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L160-L160)
4. The system checks that the acting user is included in the initial account lock set and rejects the request if not. [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
5. The system reads the sign-in session and the user account for the acting user. [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333)
6. The system checks that the request does not break this rule: Authentication required. [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
7. The system reads User account. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
8. The system checks that the invitation email is valid. [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485)
9. The system calculates the invitation expiry as seven days from now. [workspaces/public.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L488-L488)
10. The system creates a new workspace invitation record. [workspaces/public.py:489-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L489-L499)

## Alternative and Exception Flows

- If the CSRF token does not match the CSRF hash of the sign-in session, the system rejects the request with "CSRF token is invalid". [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343)
- If the invitation email cannot be normalized, the system rejects the request with "Invalid invitation email". [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485)
- Internal checks: BR-GEN-1405, BR-GEN-1406, BR-GEN-1756, BR-GEN-2255, BR-GEN-2457, BR-GEN-3073, BR-GEN-3136, BR-GEN-3137, BR-GEN-3225, BR-GEN-881, BR-GEN-905, BR-GEN-912, BR-GEN-913, BR-GEN-918, BR-GEN-997 [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29) [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)

## Postconditions

- The system creates a new workspace invitation record. [workspaces/public.py:489-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L489-L499)

## Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1182: Rejected with "CSRF token is invalid" when a CSRF token is supplied and it does not match the authenticated session's CSRF token [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343)
- BR-GEN-1405: Rejected with "Workspace revision changed" when the expected revision differs from the actual revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- BR-GEN-1406: Rejected with "Workspace revision is required" when the expected revision is missing [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-178: Expected revision must be between 1 and 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3073: Rejected with "Member not found" when the target user ID is given but absent from the membership list and the role is member [workspaces/access.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L95-L96)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-881: Rejected with "Workspace owner required" when the requester's role is not owner [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-913: Rejected with "Workspace not found" when no actor is resolved for the request [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88)
- BR-GEN-914: Rejected with "Workspace owner required" when the actor's role is not owner, or the workspace owner is not the actor, or the actor's owner user is not the actor [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-918: Rejected with "Actor must be included in the initial account lock set" when an actor is given that is not included in the account lock set [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-GEN-997: Rejected with "Authentication required" [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-WOR-03: Invitation email must be between 3 and 320 characters long [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159)
- BR-WOR-04: Invitation email must be between 3 and 320 characters long [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159)
- BR-WOR-06: Invitation expected revision must be at least 1 [workspaces/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L160-L160)
- BR-WOR-33: Rejected with "Invalid invitation email" (condition: normalize account email raises ValueError) [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485)
- BR-WOR-99: This calculation rule applies to a listed workspace invitation operation, but no rule text was supplied describing its logic. [workspaces/public.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L488-L488)

## Test Scenarios

- [Test Scenarios: Workspace membership and invitation management](fn-tests--cap-eeecd959) [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)

## Traceability

| Item | Code |
|---|---|
| S1 | `invitation_create` [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348) |
| S3 | — [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159) [workspaces/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L160-L160) |
| S4 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| S5 | `lock_account_lifecycle` [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333) |
| S6 | `lock_account_lifecycle` [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) |
| S7 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S8 | `create_invitation_in_uow` [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485) |
| S9 | `create_invitation_in_uow` [workspaces/public.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L488-L488) |
| S10 | `create_invitation_in_uow` [workspaces/public.py:489-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L489-L499) |
| E1 | `lock_account_lifecycle` [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343) |
| E2 | `create_invitation_in_uow` [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485) |
| UC-WOR-04 | `invitation_create` [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
