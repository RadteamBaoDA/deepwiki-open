# UC-WOR-06: Revoke a workspace invitation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-WOR-06 | The system updates WorkspaceInvitation. | User with account write access | DELETE /api/v1/workspaces/{workspace_id}/invitations/{invitation_id} | inferred [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data WorkspaceInvitation
  a1->>s1: Revoke a workspace invitation
  s1->>s1: validates the request
  s1->>d1: reads
  s1->>s1: checks row
  s1->>s1: checks
  s1->>d2: updates
  s1-->>a1: result
  break rejected
  s1-->>a1: Actor must be included in the initial a…
  end
  break rejected
  s1-->>a1: Authentication required
  end
  break rejected
  s1-->>a1: CSRF token is invalid
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  Note over s1: 11 more exceptions: see table
```

[workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265)

## Preconditions

- Requires account write. [workspaces/routes.py:269-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L269-L269)

## Main Flow

1. User with account write access calls DELETE /api/v1/workspaces/{workspace_id}/invitations/{invitation_id}. [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265)
2. The system checks that the invitation identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system reads Login session, Account owner. [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333)
4. The system confirms that the invitation exists and rejects the request with "Invitation not found" when it does not. [workspaces/public.py:558-559](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L558-L559)
5. The system checks that the invitation is still available and rejects the request with "Invitation is no longer available" when it is not. [workspaces/public.py:560-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L560-L561)
6. The system updates WorkspaceInvitation. [workspaces/public.py:562-562](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L562-L562)
7. The system checks that the supplied workspace revision is a positive whole number and rejects it with "Invalid workspace revision" otherwise. [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Actor must be included in the initial account lock set" when the acting user is set and is not among the account IDs locked for the request [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) | Actor must be included in the initial account lock set |  | [BR-GEN-960](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication required" when auth session is None, or auth_session.owner_id differs from actor_user_id, or auth_session.expires_at is at or before datetime.now(UTC) [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) | Authentication required |  | [BR-GEN-1069](fn-rules--cap-gen) |
| E3 | Rejected with "CSRF token is invalid" when a CSRF token is supplied and does not match the session's CSRF token [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343) | CSRF token is invalid |  | [BR-GEN-1308](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Authentication required" when the actor is missing [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace not found" when the actor is missing [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88) | Workspace not found |  | [BR-GEN-950](fn-rules--cap-gen) |
| E10 | Rejected with "Workspace owner required" when _owner.role is not "owner" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E11 | Rejected with "Workspace revision is required" when no expected workspace revision is supplied [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27) | Workspace revision is required |  | [BR-GEN-1567](fn-rules--cap-gen) |
| E12 | Rejected with "Workspace revision changed" when the expected workspace revision differs from the actual workspace revision [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29) | Workspace revision changed |  | [BR-GEN-1566](fn-rules--cap-gen) |
| E13 | Rejected with "Invitation not found" when the workspace invitation is not found [workspaces/public.py:558-559](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L558-L559) | Invitation not found |  | [BR-WOR-61](fn-rules--cap-eeecd959) |
| E14 | Rejected with "Invitation is no longer available" when the invitation is no longer live [workspaces/public.py:560-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L560-L561) | Invitation is no longer available |  | [BR-WOR-36](fn-rules--cap-eeecd959) |
| E15 | Rejected with "Invalid workspace revision" when the value is not made only of ASCII digits or is less than 1 [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79) | Invalid workspace revision |  | [BR-GEN-2387](fn-rules--cap-gen) |


## Postconditions

- The system updates WorkspaceInvitation. [workspaces/public.py:562-562](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L562-L562)

## Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1069](fn-rules--cap-gen), [BR-GEN-1308](fn-rules--cap-gen), [BR-GEN-1566](fn-rules--cap-gen), [BR-GEN-1567](fn-rules--cap-gen), [BR-GEN-2387](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-950](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-GEN-960](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-WOR-36](fn-rules--cap-eeecd959), [BR-WOR-61](fn-rules--cap-eeecd959) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)

## Test Scenarios

- [Test Scenarios: Workspace access and account lifecycle](fn-tests--cap-eeecd959) [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265)

## Traceability

| Item | Code |
|---|---|
| S1 | — [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) |
| S3 | `lock_account_lifecycle` [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S4 | `revoke_invitation_in_uow` [workspaces/public.py:558-559](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L558-L559) |
| S5 | `revoke_invitation_in_uow` [workspaces/public.py:560-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L560-L561) |
| S6 | `revoke_invitation_in_uow` [workspaces/public.py:562-562](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L562-L562) |
| S7 | `_if_match` [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79) |
| E1 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| E2 | `lock_account_lifecycle` [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) |
| E3 | `lock_account_lifecycle` [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E7 | `lock_account_lifecycle` [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348) |
| E8 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E9 | `lock_owner_management` [workspaces/access.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L87-L88) |
| E10 | `lock_owner_management` [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94) |
| E11 | `require_revision` [workspaces/access.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L26-L27) |
| E12 | `require_revision` [workspaces/access.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L28-L29) |
| E13 | `revoke_invitation_in_uow` [workspaces/public.py:558-559](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L558-L559) |
| E14 | `revoke_invitation_in_uow` [workspaces/public.py:560-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L560-L561) |
| E15 | `_if_match` [workspaces/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L78-L79) |
| UC-WOR-06 | `invitation_revoke` [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) |
