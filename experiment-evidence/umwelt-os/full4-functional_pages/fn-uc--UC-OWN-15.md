# UC-OWN-15: Accept workspace invitation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-15 | Let a signed-in or invited user accept a workspace invitation so they gain membership in that workspace. | Signed-in user | Signed-in user chooses "Accept invitation" on Invite accept | inferred [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |

- Side effects: Workspace, WorkspaceInvitation [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Side effects (conditional): Login session, Account owner, Linked Google Account [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

> Note: +17 more in the rule catalogue [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
> Note: flow may be incomplete [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant u1 as UI Invite accept
  participant s1 as System
  participant d1 as Data AuthSession
  participant d2 as Data AuthSession , Owner , WorkspaceInv…
  participant d3 as Data Owner
  participant d4 as Data
  a1->>u1: Accept invitation
  u1->>s1: Accept workspace invitation
  s1->>s1: checks
  opt may update AuthSession
  s1->>d1: updates
  end
  s1->>d2: reads
  opt may create Owner
  s1->>d3: creates
  end
  s1->>d4: creates
  opt may create GoogleIdentity
  s1->>d4: creates
  end
  s1->>d4: writes
  s1->>d4: reads
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Invitation acceptance is not enabled
  end
  break rejected
  s1-->>u1: Origin is not allowed
  end
  break rejected
  s1-->>u1: Too many invitation attempts
  end
  Note over s1: 21 more exceptions: see table
```

[invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Main Flow

1. The signed-in user chooses Accept invitation on the invite accept screen, which requests a workspace membership. [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
2. The system checks that the request does not break this rule: Google enrollment requires anonymous invitation acceptance; invariant violated: actor must not be None; Invitation belongs to another account. [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
3. The system may update the login session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
4. The system reads Login session, Account owner, WorkspaceInvitation. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527)
5. The system may create Account owner. [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386)
6. The system creates the workspace membership for the user in the workspace. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)
7. The system may create a linked Google account. [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)
8. The system creates or updates the workspace invitation and the workspace membership to record the acceptance. [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653) [workspaces/public.py:654-654](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L654-L654)
9. The system reads the workspace to confirm the membership and return the workspace details. [workspaces/public.py:261-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L261-L269)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Invitation acceptance is not enabled" when multi-workspace support is not enabled [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393) | Invitation acceptance is not enabled |  | [BR-GEN-3578](fn-rules--cap-gen) |
| E3 | Rejected with "Origin is not allowed" when the request origin is not allowed [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395) | Origin is not allowed |  | [BR-OWN-45](fn-rules--cap-9056fbe1) |
| E4 | Rejected with "Too many invitation attempts" when the invitation request is not allowed [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138) | Too many invitation attempts |  | [BR-OWN-82](fn-rules--cap-9056fbe1) |
| E5 | Rejected with "Origin is not allowed" when the request origin is not allowed [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) | Origin is not allowed |  | [BR-GEN-2308](fn-rules--cap-gen) |
| E6 | Rejected with "Authentication required" when no access token is provided [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) | Authentication required |  | [BR-GEN-2918](fn-rules--cap-gen) |
| E7 | Rejected with "Authentication required" when the row is None, or row.expires_at is less than or equal to now [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) | Authentication required |  | [BR-GEN-3353](fn-rules--cap-gen) |
| E8 | Rejected with "Invalid email identifier" when the normalized identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) | Invalid email identifier |  | [BR-GEN-1988](fn-rules--cap-gen) |
| E9 | Rejected with "Invalid email identifier" when the email local part or domain is empty, or the local part is longer than 64 characters [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) | Invalid email identifier |  | [BR-GEN-2785](fn-rules--cap-gen) |
| E10 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E12 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E13 | Rejected with "Authentication required" when no active account is found for the session's owner [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) | Authentication required |  | [BR-GEN-939](fn-rules--cap-gen) |
| E14 | Rejected with "CSRF token is invalid" when the CSRF token does not match the session's signed CSRF proof [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) | CSRF token is invalid |  | [BR-GEN-2313](fn-rules--cap-gen) |
| E15 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured | The validation result is unknown. Try again.  [en-us/sources.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1-L1) | [BR-GEN-2875](fn-rules--cap-gen) |
| E16 | Rejected with "CSRF token is invalid" when the CSRF token does not validate against the CSRF cookie [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405) | CSRF token is invalid |  | [BR-OWN-46](fn-rules--cap-9056fbe1) |
| E17 | Rejected with "Invitation is no longer available" when the invitation is no longer live [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529) | Invitation is no longer available |  | [BR-GEN-2306](fn-rules--cap-gen) |
| E18 | Rejected with "invariant violated: row must not be None" when the brief schedule record for the workspace and owner is missing [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531) | invariant violated: row must not be None |  | [BR-GEN-3376](fn-rules--cap-gen) |
| E19 | Rejected with "Google enrollment requires anonymous invitation acceptance" when the caller is signed in and the request asks for Google enrollment [workspaces/routes.py:432-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L432-L435) | Google enrollment requires anonymous invitation acceptance |  | [BR-OWN-128](fn-rules--cap-9056fbe1) |
| E20 | Rejected with "Enrollment is no longer available" when the enrollment cookie is missing [workspaces/routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L158-L159) | Enrollment is no longer available |  | [BR-OWN-64](fn-rules--cap-9056fbe1) |
| E21 | Rejected with "Enrollment is no longer available" when the invitation proof is not a valid record, or its invitation, email, CSRF cookie, subject, or issuer does not match the request [workspaces/routes.py:174-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L174-L182) | Enrollment is no longer available |  | [BR-OWN-112](fn-rules--cap-9056fbe1) |
| E22 | Rejected with "Actor must be included in the initial account lock set" when the acting user is set and is not among the account IDs locked for the request [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) | Actor must be included in the initial account lock set |  | [BR-GEN-960](fn-rules--cap-gen) |
| E23 | Rejected with "Authentication required" when auth session is None, or auth_session.owner_id differs from actor_user_id, or auth_session.expires_at is at or before datetime.now(UTC) [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) | Authentication required |  | [BR-GEN-1069](fn-rules--cap-gen) |
| E24 | Rejected with "CSRF token is invalid" when a CSRF token is supplied and does not match the session's CSRF token [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343) | CSRF token is invalid |  | [BR-GEN-1308](fn-rules--cap-gen) |
| E25 | Rejected with "Authentication required" when the actor is missing [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |


## Postconditions

- The system may update the login session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
- The system may create Account owner. [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386)
- The system creates the workspace membership for the user in the workspace. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)
- The system may create a linked Google account. [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)
- The system creates or updates the workspace invitation and the workspace membership to record the acceptance. [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653) [workspaces/public.py:654-654](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L654-L654)

## Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1069](fn-rules--cap-gen), [BR-GEN-1308](fn-rules--cap-gen), [BR-GEN-1569](fn-rules--cap-gen), [BR-GEN-1988](fn-rules--cap-gen), [BR-GEN-2306](fn-rules--cap-gen), [BR-GEN-2308](fn-rules--cap-gen), [BR-GEN-2313](fn-rules--cap-gen), [BR-GEN-2397](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2785](fn-rules--cap-gen), [BR-GEN-2875](fn-rules--cap-gen), [BR-GEN-2918](fn-rules--cap-gen), [BR-GEN-2944](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3353](fn-rules--cap-gen), [BR-GEN-3376](fn-rules--cap-gen), [BR-GEN-3578](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-744](fn-rules--cap-gen), [BR-GEN-749](fn-rules--cap-gen), [BR-GEN-797](fn-rules--cap-gen), [BR-GEN-939](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-960](fn-rules--cap-gen), [BR-OWN-103](fn-rules--cap-9056fbe1), [BR-OWN-112](fn-rules--cap-9056fbe1), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-128](fn-rules--cap-9056fbe1), [BR-OWN-13](fn-rules--cap-9056fbe1), [BR-OWN-16](fn-rules--cap-9056fbe1), [BR-OWN-18](fn-rules--cap-9056fbe1), [BR-OWN-28](fn-rules--cap-9056fbe1), [BR-OWN-29](fn-rules--cap-9056fbe1), [BR-OWN-32](fn-rules--cap-9056fbe1), [BR-OWN-42](fn-rules--cap-9056fbe1), [BR-OWN-43](fn-rules--cap-9056fbe1), [BR-OWN-45](fn-rules--cap-9056fbe1), [BR-OWN-46](fn-rules--cap-9056fbe1), [BR-OWN-47](fn-rules--cap-9056fbe1), [BR-OWN-48](fn-rules--cap-9056fbe1), [BR-OWN-58](fn-rules--cap-9056fbe1), [BR-OWN-60](fn-rules--cap-9056fbe1), [BR-OWN-63](fn-rules--cap-9056fbe1), [BR-OWN-64](fn-rules--cap-9056fbe1), [BR-OWN-68](fn-rules--cap-9056fbe1), [BR-OWN-69](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-OWN-80](fn-rules--cap-9056fbe1), [BR-OWN-82](fn-rules--cap-9056fbe1) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)

## Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Open Questions

- +17 more in the rule catalogue [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- flow may be incomplete [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Traceability

| Item | Code |
|---|---|
| S1 | `useInviteRequests` [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |
| S2 | — [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [workspaces/routes.py:432-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L432-L435) [workspaces/routes.py:459-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L459-L460) [workspaces/routes.py:461-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L461-L462) |
| S3 | `_account_session` [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527) [auth/public.py:285-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L285-L287) [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) [auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333) |
| S5 | `provision_invited_account_in_uow` [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386) |
| S6 | `provision_default_workspace_in_uow` [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156) |
| S7 | `provision_invited_account_in_uow` [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397) |
| S8 | `accept_invitation_in_uow` [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653) [workspaces/public.py:654-654](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L654-L654) |
| S9 | `list_workspaces` [workspaces/public.py:261-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L261-L269) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `_admit_invitation_caller` [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393) |
| E3 | `_admit_invitation_caller` [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395) |
| E4 | `_allow_invitation_attempt` [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138) |
| E5 | `require_account_write` [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) |
| E6 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| E7 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| E8 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E9 | `normalize_account_email` [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) |
| E10 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E11 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E12 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E13 | `_account_session` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| E14 | `require_account_write` [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| E15 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E16 | `_admit_invitation_caller` [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405) |
| E17 | `invitation_target` [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529) |
| E18 | `invitation_target` [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531) |
| E19 | `invitation_accept` [workspaces/routes.py:432-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L432-L435) |
| E20 | `_consume_google_enrollment` [workspaces/routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L158-L159) |
| E21 | `_consume_google_enrollment` [workspaces/routes.py:174-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L174-L182) |
| E22 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| E23 | `lock_account_lifecycle` [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) |
| E24 | `lock_account_lifecycle` [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343) |
| E25 | `lock_account_lifecycle` [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348) |
| UC-OWN-15 | `useInviteRequests` [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |

> Coverage: the analysed code path for this use case is incomplete.
