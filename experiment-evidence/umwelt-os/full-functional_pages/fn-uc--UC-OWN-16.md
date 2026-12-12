# UC-OWN-16: Accept workspace invitation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-16 [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Goal: The system creates Workspace, WorkspaceMembership. [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Actors: Any authenticated user [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Trigger: Any authenticated user chooses "Accept invitation" on Invite accept [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Side effects: Workspace [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Side effects (conditional): Account Owner, Google Account Link [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Confidence: inferred [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

> Note: +17 more in the rule catalogue [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
> Note: flow may be incomplete [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Preconditions

- Requires get auth redis. [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Main Flow

1. The authenticated user chooses Accept invitation on the Invite accept screen. [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
2. The system checks that the password is between 12 and 128 characters, the token is between 40 and 256 characters, Google enrollment requires anonymous invitation acceptance, the actor is present, and the invitation does not belong to another account. [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
3. The system reads Account Owner, WorkspaceInvitation. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527)
4. The system may create Account Owner. [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386)
5. The system creates the workspace and the workspace membership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)
6. The system may create a Google account link. [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)
7. The system creates the workspace membership. [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653)
8. The system reads the workspace. [workspaces/public.py:261-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L261-L269)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If invitation acceptance is not enabled, the request is refused with the message Invitation acceptance is not enabled. [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393)
- If the request origin is not allowed, the request is refused with the message Origin is not allowed. [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395)
- If too many invitation attempts have been made, the request is refused with the message Too many invitation attempts. [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138)
- If the request origin is not allowed, the request is refused with the message Origin is not allowed. [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178)
- If no token is supplied, the request is refused with the message Authentication required. [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- If the condition is not met, the system shows "Authentication required". [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- If the condition is not met, the system shows "Authentication required". [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- If the email identifier is longer than 320 characters, is not a single-@ address, or contains whitespace, the request is refused with the message Invalid email identifier. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the actor ID is not a positive integer, the request is refused with the message A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the request is refused with the message A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)
- If the CSRF token is invalid, the request is refused with the message CSRF token is invalid. [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185)
- If CSRF signing is not configured, the request is refused with the message CSRF protection is not configured. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

## Postconditions

- The system may create Account Owner. [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386)
- The system creates the workspace and the workspace membership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)
- The system may create a Google account link. [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)
- The system creates the workspace membership. [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653)

## Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1386: Rejected when the expiry time is at or before now, or is later than now plus the CSRF maximum age in seconds [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1974: Rejected with "Invitation is no longer available" when the invitation is not live for the supplied row and digest [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529)
- BR-GEN-1975: Rejected with "Origin is not allowed" when the origin is not allowed by the settings [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178)
- BR-GEN-1981: Rejected with "CSRF token is invalid" when the CSRF token is not valid, or the CSRF token does not match the CSRF hash stored for the session [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185)
- BR-GEN-2035: Rejected when the cookie is missing or the submitted value is missing [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2362: Rejected with "CSRF protection is not configured" when the secret is missing [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-2403: Rejected with "Authentication required" when the token is missing [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- BR-GEN-2425: Rejected with "Authentication required" when the time elapsed since the last seen time is greater than the idle period in hours; state idle [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2773: Rejected with "Authentication required" when no matching record exists, or the record's expiry time is at or before the current time (state: None) [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- BR-GEN-2794: Rejected with "invariant violated: row must not be None" when the session or membership record cannot be found [dashboard/briefs.py:1412-1413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1412-L1413) [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531)
- BR-GEN-2955: Rejected with "Invitation acceptance is not enabled" when multi-workspace access is not enabled in the settings [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3255: Rejected with "Workspace not found" when the workspace is missing (state: None) [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-676: Telegram token is invalid [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74)
- BR-GEN-756: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-788: Rejected when the source type is missing or is 'manual' (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-GEN-901: Rejected with "Authentication required" when the account is None, in state None [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-911: Rejected with "Actor must be included in the initial account lock set" when the acting user ID is present and is not among the permitted IDs; states: None [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-OWN-12: Choose a password must be between 12 and 128 characters long [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210)
- BR-OWN-15: Choose a password must be between 12 and 128 characters long [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210)
- BR-OWN-17: Password must contain 12 to 128 characters [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370)
- BR-OWN-23: Token must be between 40 and 256 characters long [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
- BR-OWN-31: Rejected with "Incomplete Google identity" when exactly one of the Google subject and the Google issuer is provided on the invite request for a workspace membership [auth/public.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L371-L372)
- BR-OWN-32: Rejected with "Password must contain 12 to 128 characters" when the password length is outside the range 12 to 128 characters inclusive [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370)
- BR-OWN-33: Rejected with "Origin is not allowed" when the origin is not allowed [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395)
- BR-OWN-34: Rejected with "CSRF token is invalid" when the CSRF cookie and token pair is not valid [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405)
- BR-OWN-37: Rejected with "invariant violated: actor must not be None" when the actor is missing; states: None [workspaces/routes.py:459-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L459-L460)
- BR-OWN-38: Rejected with "Invitation belongs to another account" when the actor's email differs from the target's email [workspaces/routes.py:461-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L461-L462)
- BR-OWN-48: Rejected with "Authentication or password enrollment required" when an existing membership is present or no password is supplied in the body (state: None) [workspaces/routes.py:464-467](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L464-L467)
- BR-OWN-51: Rejected with "Invalid verified Google identity" when the Google issuer does not match the expected Google issuer, the Google subject is missing, or the Google subject is longer than 255 characters [auth/public.py:382-383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L382-L383)
- BR-OWN-52: Rejected with "Enrollment is no longer available" when the invite handle is missing while the state is None [workspaces/routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L158-L159)
- BR-OWN-62: Rejected with "Too many invitation attempts" when the invite use request for the workspace membership is not allowed [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138)
- BR-OWN-70: Rejected with "Invitation is no longer available" when the multi-workspace setting is not enabled or the active account is None, with the account state being None, active, or owner and the role being owner [workspaces/routes.py:476-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L476-L485)
- BR-OWN-77: Rejected with "Enrollment is no longer available" when the proof is not a dictionary, or its fields do not match the digest, email, CSRF cookie, subject, or issuer [workspaces/routes.py:174-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L174-L182)
- BR-OWN-88: Rejected with "Google enrollment requires anonymous invitation acceptance" when the requester is signed in and the request includes a Google enrollment [workspaces/routes.py:432-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L432-L435)

## Screens

- Invite accept [invite/invite-accept.tsx:91-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L91-L115)

## Test Scenarios

- [Test Scenarios: Workspace membership and invitation sharing](fn-tests--cap-9056fbe1) [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Open Questions

- +17 more in the rule catalogue [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- flow may be incomplete [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Traceability

| Item | Code |
|---|---|
| S1 | `useInviteRequests` [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |
| S2 | — [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [workspaces/routes.py:432-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L432-L435) [workspaces/routes.py:459-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L459-L460) [workspaces/routes.py:461-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L461-L462) |
| S3 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527) [auth/public.py:285-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L285-L287) [auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325) |
| S4 | `provision_invited_account_in_uow` [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386) |
| S5 | `provision_default_workspace_in_uow` [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156) |
| S6 | `provision_invited_account_in_uow` [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397) |
| S7 | `accept_invitation_in_uow` [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653) |
| S8 | `list_workspaces` [workspaces/public.py:261-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L261-L269) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `_admit_invitation_caller` [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393) |
| E3 | `_admit_invitation_caller` [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395) |
| E4 | `_allow_invitation_attempt` [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138) |
| E5 | `require_account_write` [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) |
| E6 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| E7 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| E8 | `_account_session` [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| E9 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E10 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E11 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E12 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E13 | `_account_session` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| E14 | `require_account_write` [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| E15 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| UC-OWN-16 | `useInviteRequests` [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |

> Coverage: the analysed code path for this use case is incomplete.
