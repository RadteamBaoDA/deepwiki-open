# UC-OWN-05: POST /api/v1/workspaces/{workspace_id}/invitations WorkspaceInvitation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-05 [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
- Goal: The system creates WorkspaceInvitation. [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
- Actors: External client [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
- Trigger: POST /api/v1/workspaces/{workspace_id}/invitations [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
- Confidence: inferred [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)

## Preconditions

- Requires account write. [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)

## Main Flow

1. The external client submits a request to invite a person to a workspace. [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)
2. The system checks that the workspace identifier has the required format and that the email and expected revision values are within their allowed limits. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159)
3. The system checks that the email is between 3 and 320 characters long and that the expected revision is at least 1. [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159) [workspaces/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L160-L160)
4. The system checks that the request does not break this rule: Actor must be included in the initial account lock set. [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
5. The system reads Account Owner. [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325)
6. The system checks that the request does not break this rule: Workspace not found. [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88)
7. The system normalizes the email address and rejects it if it is not a valid address. [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485)
8. The system sets the invitation expiry to seven days from the current time. [workspaces/public.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L488-L488)
9. The system creates a new workspace invitation record for the email address. [workspaces/public.py:489-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L489-L499)

## Alternative and Exception Flows

- If the requesting user is not included in the accounts locked for the transaction, the request is refused with the message Actor must be included in the initial account lock set. [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- If the workspace does not exist, the request fails with the message Workspace not found. [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- If the requesting user has no membership in the workspace, the request fails with the message Workspace not found. [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- If the condition is not met, the system shows "Member not found". [workspaces/access.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L95-L96)
- If no expected revision is supplied, the request fails with the message Workspace revision is required. [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- If the expected revision differs from the current workspace revision, the request fails with the message Workspace revision changed. [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- If the email address cannot be normalized, the request fails with the message Invalid invitation email. [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485)
- If the normalized email is longer than 320 characters, does not contain exactly one at-sign, or contains whitespace, the request fails with the message Invalid email identifier. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)

## Postconditions

- The system creates a new workspace invitation record for the email address. [workspaces/public.py:489-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L489-L499)

## Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1383: Rejected with "Workspace revision changed" when the expected revision differs from the actual revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29)
- BR-GEN-1384: Rejected with "Workspace revision is required" when the expected revision is None [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-183: Expected revision must be between 1 and 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3255: Rejected with "Workspace not found" when the workspace is missing (state: None) [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-911: Rejected with "Actor must be included in the initial account lock set" when the acting user ID is present and is not among the permitted IDs; states: None [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-OWN-04: Email address must be between 3 and 320 characters long [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159)
- BR-OWN-05: Email address must be between 3 and 320 characters long [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159)
- BR-OWN-07: Expected revision must be between 1 and 9007199254740991 [workspaces/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L160-L160)
- BR-OWN-36: Rejected with "Workspace not found" when the actor is missing; states: None [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88)
- BR-OWN-60: Rejected with "Invalid invitation email" when the invitation's account email cannot be normalized [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485)
- BR-OWN-94: Rejected with "Member not found" when the target user identifier is not None and is not among the memberships; roles=member [workspaces/access.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L95-L96)
- BR-OWN-98: The calculation applies to creating invitations within a workspace. [workspaces/public.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L488-L488)

## Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239)

## Traceability

| Item | Code |
|---|---|
| S1 | `invitation_create` [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348) |
| S3 | — [workspaces/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L159-L159) [workspaces/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L160-L160) |
| S4 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| S5 | `lock_account_lifecycle` [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) |
| S6 | `lock_owner_management` [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88) |
| S7 | `create_invitation_in_uow` [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485) |
| S8 | `create_invitation_in_uow` [workspaces/public.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L488-L488) |
| S9 | `create_invitation_in_uow` [workspaces/public.py:489-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L489-L499) |
| E1 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| E2 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E3 | `lock_owner_management` [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88) |
| E4 | `lock_owner_management` [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94) |
| E5 | `lock_owner_management` [workspaces/access.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L95-L96) |
| E6 | `require_revision` [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27) |
| E7 | `require_revision` [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29) |
| E8 | `create_invitation_in_uow` [workspaces/public.py:482-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L482-L485) |
| E9 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| UC-OWN-05 | `invitation_create` [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) |
