# UC-OWN-15: Accept workspace invitation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-15 [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Goal: An authenticated user joins a workspace by accepting an invitation, which grants a workspace membership with the invited role. [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Actors: Any authenticated user [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Trigger: Any authenticated user chooses "Accept invitation" on Invite accept [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Side effects: Workspace, WorkspaceInvitation [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Side effects (conditional): Login session, Share document, Google Sign-In Identity [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Confidence: inferred [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

> Note: +21 more in the rule catalogue [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
> Note: flow may be incomplete [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Main Flow

1. Any authenticated user chooses Accept invitation on the Invite accept screen to join the workspace named in the invitation. [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
2. The system checks that Google enrollment requires anonymous invitation acceptance, that the acting user is present, and that the invitation does not belong to another account. [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
3. The system may update the login session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
4. The system reads the login session, the shared document and the workspace invitation. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527)
5. The system may create a shared document. [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386)
6. The system creates the workspace and the workspace membership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)
7. The system may create a Google sign-in identity. [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)
8. The system creates or updates the workspace invitation and the workspace membership. [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653) [workspaces/public.py:654-654](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L654-L654)
9. The system reads the workspace. [workspaces/public.py:261-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L261-L269)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If multi-workspace is not enabled in the settings, the system rejects the request with 'Invitation acceptance is not enabled'. [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393)
- If the request origin is not allowed by the settings, the system rejects the request with 'Origin is not allowed'. [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395)
- If too many invitation attempts have been made, the system rejects the request with 'Too many invitation attempts'. [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138)
- If the request origin is not allowed by the settings, the system rejects the request with 'Origin is not allowed'. [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178)
- If no token is supplied, the system rejects the request with 'Authentication required'. [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- If the condition is not met, the system shows "Authentication required". [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- If the email identifier is longer than 320 characters, does not contain exactly one @, or contains whitespace, the system rejects it with 'Invalid email identifier'. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the actor ID is not a positive integer, the system rejects the request with 'A positive actor ID is required'. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the system rejects the request with 'A positive membership revision is required'. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)
- If the submitted CSRF token does not match the expected token for the session, the system rejects the request with 'CSRF token is invalid'. [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185)
- If CSRF signing is not configured, the system rejects the request with 'CSRF protection is not configured'. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- If the CSRF token does not match the cookie bound to the anonymous Google proof, the system rejects the request with 'CSRF token is invalid'. [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405)

## Postconditions

- The system may update the login session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
- The system may create a shared document. [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386)
- The system creates the workspace and the workspace membership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)
- The system may create a Google sign-in identity. [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)
- The system creates or updates the workspace invitation and the workspace membership. [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653) [workspaces/public.py:654-654](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L654-L654)

## Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1182: Rejected with "CSRF token is invalid" when the CSRF hash is supplied and does not match the authenticated session's CSRF hash [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343)
- BR-GEN-1408: Rejected when the expiry time is at or before now, or is later than now plus the CSRF maximum age in seconds [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1987: Rejected with "Invitation is no longer available" when the invitation is not live for the supplied row and digest [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529)
- BR-GEN-1988: Rejected with "Origin is not allowed" when the request origin is not allowed by the configured settings [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178)
- BR-GEN-1991: Rejected with "CSRF token is invalid" when the CSRF token is invalid or does not match the stored CSRF hash of the session [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185)
- BR-GEN-2047: Rejected when the cookie is missing or the submitted value is missing [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2362: Rejected with "CSRF protection is not configured" when no secret is provided [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-2395: Rejected with "Authentication required" when no token is provided [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- BR-GEN-2413: Rejected with "Authentication required" when the elapsed time since the last seen time exceeds the allowed idle hours, and the state is idle (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`) [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2752: Rejected with "Authentication required" when no record is found (state None), or its expiry time is at or before the current time [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- BR-GEN-2771: Rejected with "invariant violated: row must not be None" when the login session or workspace membership record is missing or its state is None [dashboard/briefs.py:1412-1413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1412-L1413) [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531)
- BR-GEN-2929: Rejected with "Invitation acceptance is not enabled" [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is None [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-747: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-792: Rejected when the source type is missing or is 'manual' (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-GEN-903: Rejected with "Authentication required" when no account is present, with state None [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-912: Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-918: Rejected with "Actor must be included in the initial account lock set" when the acting user is present but is not among the permitted user IDs [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-GEN-997: Rejected with "Authentication required" [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
- BR-OWN-101: Rejected with "Enrollment is no longer available" when the proof is not a dictionary, or the proof fields do not match the digest, email, CSRF cookie, subject, or issuer [workspaces/routes.py:174-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L174-L182)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-116: Rejected with "Google enrollment requires anonymous invitation acceptance" [workspaces/routes.py:432-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L432-L435)
- BR-OWN-13: Choose a password must be between 12 and 128 characters long [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210)
- BR-OWN-16: Choose a password must be between 12 and 128 characters long [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210)
- BR-OWN-18: Password must contain 12 to 128 characters [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370)
- BR-OWN-28: Telegram token is invalid [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74)
- BR-OWN-29: Invitation accept token must be between 40 and 256 characters long [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
- BR-OWN-32: Rejected with "Unsafe authorization URL" when the request is not safe [core/safe-url.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/safe-url.ts#L19-L19)
- BR-OWN-40: Rejected with "Incomplete Google identity" when exactly one of the Google subject and the Google issuer is missing; the state is None [auth/public.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L371-L372)
- BR-OWN-41: Rejected with "Password must contain 12 to 128 characters" when the password length is not between 12 and 128 characters inclusive [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370)
- BR-OWN-42: Rejected with "Origin is not allowed" when the origin is not allowed [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395)
- BR-OWN-43: Rejected with "CSRF token is invalid" when the CSRF cookie and the submitted CSRF token do not validate against each other [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405)
- BR-OWN-44: Rejected with "invariant violated: actor must not be None" when the actor is missing (only when `auth is not None`) [workspaces/routes.py:459-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L459-L460)
- BR-OWN-45: Rejected with "Invitation belongs to another account" when the actor's email does not match the target's email (only when `auth is not None`) [workspaces/routes.py:461-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L461-L462)
- BR-OWN-53: Rejected with "Authentication or password enrollment required" when an existing record exists or no password is supplied (states: None) [workspaces/routes.py:464-467](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L464-L467)
- BR-OWN-56: Rejected with "Invalid verified Google identity" (only when `google_subject is not None`) [auth/public.py:382-383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L382-L383)
- BR-OWN-57: Rejected with "Enrollment is no longer available" when the invite handle is absent, in the None state [workspaces/routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L158-L159)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-OWN-72: Rejected with "Too many invitation attempts" when the invite request is not permitted for the workspace membership [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138)
- BR-OWN-92: Rejected with "Invitation is no longer available" [workspaces/routes.py:476-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L476-L485)

## Screens

- Invite accept [invite/invite-accept.tsx:91-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L91-L115)

## Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Open Questions

- +21 more in the rule catalogue [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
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
| E9 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E10 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E11 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E12 | `_account_session` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| E13 | `require_account_write` [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| E14 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E15 | `_admit_invitation_caller` [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405) |
| UC-OWN-15 | `useInviteRequests` [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |

> Coverage: the analysed code path for this use case is incomplete.
