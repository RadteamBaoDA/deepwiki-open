# UC-WOR-04: POST /api/v1/workspaces/{workspace_id}/invitations WorkspaceInvitation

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

1. An external client submits a request to invite a person to a workspace. [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
2. The request inputs are validated: the workspace identifier must match the required format, the email must be between 3 and 320 characters, and the expected revision must be at most 9007199254740991. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159)
3. The request details are checked for completeness. [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159) [workspaces/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L160-L160)
4. The acting account must be included in the initial account lock set. [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
5. The login session and the share document are read. [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333)
6. The system checks that the request is authenticated for the acting user. [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
7. The share document is read. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
8. The invitation email is checked for validity. [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485)
9. The invitation expiry is calculated as seven days from the current time. [workspaces/public.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L488-L488)
10. An invitation record is created for the workspace. [workspaces/public.py:489-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L489-L499)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Actor must be included in the initial account lock set". [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
- If the condition is not met, the system shows "CSRF token is invalid". [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- If the condition is not met, the system shows "Workspace not found". [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- If the condition is not met, the system shows "Workspace not found". [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- If the condition is not met, the system shows "Member not found". [workspaces/access.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L95-L96)
- If the condition is not met, the system shows "Workspace revision is required". [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- If the condition is not met, the system shows "Workspace revision changed". [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- If the condition is not met, the system shows "Invalid invitation email". [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485)

## Postconditions

- An invitation record is created for the workspace. [workspaces/public.py:489-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L489-L499)

## Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1182: Rejected with "CSRF token is invalid" when the CSRF hash is supplied and does not match the authenticated session's CSRF hash [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343)
- BR-GEN-1405: Rejected with "Workspace revision changed" when the expected revision differs from the actual revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- BR-GEN-1406: Rejected with "Workspace revision is required" when the expected revision is None [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-178: Expected revision must be between 1 and 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3073: Rejected with "Member not found" when the target user identifier is not None and does not appear in the memberships (role: member) [workspaces/access.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L95-L96)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is None [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-881: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-912: Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-913: Rejected with "Workspace not found" when the actor is missing [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88)
- BR-GEN-914: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-918: Rejected with "Actor must be included in the initial account lock set" when the acting user is present but is not among the permitted user IDs [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-GEN-997: Rejected with "Authentication required" [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-WOR-03: Invitation email must be between 3 and 320 characters long [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159)
- BR-WOR-04: Invitation email must be between 3 and 320 characters long [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159)
- BR-WOR-06: Invitation expected revision must be at least 1 [workspaces/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L160-L160)
- BR-WOR-33: Rejected with "Invalid invitation email" when the account email normalization fails with a value error [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485)
- BR-WOR-99: Creating a workspace invitation is subject to a calculation rule for which no calculation logic is specified. [workspaces/public.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L488-L488)

## Test Scenarios

- [Test Scenarios: Manage workspace invitations and owner account access](fn-tests--cap-eeecd959) [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)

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
| E1 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| E2 | `lock_account_lifecycle` [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) |
| E3 | `lock_account_lifecycle` [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343) |
| E4 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E8 | `lock_account_lifecycle` [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348) |
| E9 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E10 | `lock_owner_management` [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88) |
| E11 | `lock_owner_management` [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94) |
| E12 | `lock_owner_management` [workspaces/access.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L95-L96) |
| E13 | `require_revision` [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27) |
| E14 | `require_revision` [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29) |
| E15 | `create_invitation_in_uow` [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485) |
| UC-WOR-04 | `invitation_create` [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
