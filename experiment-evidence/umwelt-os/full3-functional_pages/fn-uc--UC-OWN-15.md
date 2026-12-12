# UC-OWN-15: Accept workspace invitation

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-15 [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Goal: Let a user join a workspace by accepting an invitation that was sent to them. [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Actors: Any authenticated user [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Trigger: Any authenticated user chooses "Accept invitation" on Invite accept [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Side effects: Workspace, WorkspaceInvitation [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Side effects (conditional): Sign-in session, User account, Google Account Link [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
- Confidence: inferred [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

> Note: +10 more in the rule catalogue [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
> Note: flow may be incomplete [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Main Flow

1. Any authenticated user chooses Accept invitation on the Invite accept screen, which uses the invitation to request a workspace membership. [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
2. The system checks that the request does not break this rule: Google enrollment requires anonymous invitation acceptance; invariant violated: actor must not be None; Invitation belongs to another account. [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
3. The system may update the sign-in session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
4. The system reads the sign-in session, the user account, and the workspace invitation. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527)
5. The system may create a user account. [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386)
6. The system creates the workspace and the workspace membership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)
7. The system may create a Google account link. [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)
8. The system creates or updates the workspace invitation and the workspace membership. [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653) [workspaces/public.py:654-654](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L654-L654)
9. The system reads the workspace. [workspaces/public.py:261-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L261-L269)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Invitation acceptance is not enabled". [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393)
- If the request origin is not allowed, the request fails with Origin is not allowed. [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395)
- If the condition is not met, the system shows "Too many invitation attempts". [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138)
- If the request origin is not allowed, the request fails with Origin is not allowed. [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178)
- If the CSRF token is invalid or does not match the authenticated session, the request fails with CSRF token is invalid. [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185)
- If CSRF protection has no configured secret, the request fails with CSRF protection is not configured. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- For an anonymous request, if the CSRF token does not match the login cookie, the request fails with CSRF token is invalid. [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405)
- If the invitation is no longer live, the request fails with Invitation is no longer available. [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529)
- If the condition is not met, the system shows "invariant violated: row must not be None". [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531)
- If a signed-in caller requests Google enrollment, the request fails with Google enrollment requires anonymous invitation acceptance. [workspaces/routes.py:432-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L432-L435)
- If the enrollment handle is missing when it is required, the request fails with Enrollment is no longer available. [workspaces/routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L158-L159)
- If the enrollment proof is not valid or its digest, email, CSRF cookie, subject, or issuer does not match, the request fails with Enrollment is no longer available. [workspaces/routes.py:174-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L174-L182)
- If the acting user is not included in the initial account lock set, the request fails with Actor must be included in the initial account lock set. [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
- Internal checks: BR-GEN-1408, BR-GEN-1756, BR-GEN-2047, BR-GEN-2255, BR-GEN-2395, BR-GEN-2413, BR-GEN-2752, BR-GEN-3136, BR-GEN-3137, BR-GEN-3225, BR-GEN-747, BR-GEN-792, BR-GEN-903 [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)

## Postconditions

- The system may update the sign-in session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
- The system may create a user account. [auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386)
- The system creates the workspace and the workspace membership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)
- The system may create a Google account link. [auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)
- The system creates or updates the workspace invitation and the workspace membership. [workspaces/public.py:653-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L653-L653) [workspaces/public.py:654-654](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L654-L654)

## Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1182: Rejected with "CSRF token is invalid" when a CSRF token is supplied and it does not match the authenticated session's CSRF token [auth/public.py:340-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L340-L343)
- BR-GEN-1408: Rejected when the expiry time is at or before the current time or after the current time plus the CSRF maximum age in seconds [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1987: Rejected with "Invitation is no longer available" when the invitation matching the presented token digest is not live [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529)
- BR-GEN-1988: Rejected with "Origin is not allowed" when the request origin is not allowed by the configured settings [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178)
- BR-GEN-1991: Rejected with "CSRF token is invalid" when the CSRF token does not validate against the session cookie or does not match the session's stored CSRF proof [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185)
- BR-GEN-2047: Rejected when the CSRF cookie or the submitted CSRF token is missing [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2362: Rejected with "CSRF protection is not configured" when the signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-2395: Rejected with "Authentication required" when no token is supplied [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- BR-GEN-2413: Rejected with "Authentication required" when the session has been idle for longer than the configured idle period in hours (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`) [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2752: Rejected with "Authentication required" when the auth session row is missing or its expiry time is at or before the current time [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- BR-GEN-2771: Rejected with "invariant violated: row must not be None" when no brief schedule row exists for the workspace and owner [dashboard/briefs.py:1412-1413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1412-L1413) [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531)
- BR-GEN-2929: Rejected with "Invitation acceptance is not enabled" when multi-workspace support is not enabled [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-747: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-792: Rejected when the source type is missing or is manual (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-GEN-903: Rejected with "Authentication required" when the account lookup for the session's owner returns no account [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-918: Rejected with "Actor must be included in the initial account lock set" when an actor is given that is not included in the account lock set [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
- BR-GEN-997: Rejected with "Authentication required" [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339)
- BR-OWN-101: Rejected with "Enrollment is no longer available" when the proof is not a dictionary, its invitation hash differs from the digest, its email differs from the given email, its CSRF cookie hash differs from the hash of the request's CSRF cookie, or its subject or issuer is not a string [workspaces/routes.py:174-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L174-L182)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-116: Rejected with "Google enrollment requires anonymous invitation acceptance" when the caller is signed in and requests Google enrollment [workspaces/routes.py:432-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L432-L435)
- BR-OWN-13: Choose a password must be between 12 and 128 characters long [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210)
- BR-OWN-16: Choose a password must be between 12 and 128 characters long [workspaces/schemas.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L210-L210)
- BR-OWN-18: Password must contain 12 to 128 characters [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370)
- BR-OWN-28: Telegram token is invalid [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74)
- BR-OWN-29: Invitation accept token must be between 40 and 256 characters long [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
- BR-OWN-32: Rejected with "Unsafe authorization URL" when the authorization URL is not a credential-free http or https URL [core/safe-url.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/safe-url.ts#L19-L19)
- BR-OWN-40: Rejected with "Incomplete Google identity" when exactly one of the Google subject and the Google issuer is missing [auth/public.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L371-L372)
- BR-OWN-41: Rejected with "Password must contain 12 to 128 characters" when the password character count is not between 12 and 128 [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370)
- BR-OWN-42: Rejected with "Origin is not allowed" when the origin is not allowed [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395)
- BR-OWN-43: Rejected with "CSRF token is invalid" when the CSRF token is not valid [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405)
- BR-OWN-44: Rejected with "invariant violated: actor must not be None" when no actor is resolved for the request (only when `auth is not None`) [workspaces/routes.py:459-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L459-L460)
- BR-OWN-45: Rejected with "Invitation belongs to another account" when the actor's email differs from the invitation's target email (only when `auth is not None`) [workspaces/routes.py:461-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L461-L462)
- BR-OWN-53: Rejected with "Authentication or password enrollment required" when an existing record is present or the request body has no password [workspaces/routes.py:464-467](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L464-L467)
- BR-OWN-56: Rejected with "Invalid verified Google identity" when the verified Google identity has an issuer other than Google's, an empty subject, or a subject longer than 255 characters (only when `google_subject is not None`) [auth/public.py:382-383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L382-L383)
- BR-OWN-57: Rejected with "Enrollment is no longer available" when the enrollment cookie handle is absent [workspaces/routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L158-L159)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-OWN-72: Rejected with "Too many invitation attempts" when the invitation access check is not allowed [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138)
- BR-OWN-92: Rejected with "Invitation is no longer available" [workspaces/routes.py:476-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L476-L485)

## Screens

- Invite accept [invite/invite-accept.tsx:91-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L91-L115)

## Test Scenarios

- [Test Scenarios: Owner-scoped AI chat over collected knowledge](fn-tests--cap-9056fbe1) [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)

## Open Questions

- +10 more in the rule catalogue [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221)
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
| E1 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| E2 | `_admit_invitation_caller` [workspaces/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L392-L393) |
| E3 | `_admit_invitation_caller` [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395) |
| E4 | `_allow_invitation_attempt` [workspaces/routes.py:135-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L135-L138) |
| E5 | `require_account_write` [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) |
| E6 | `require_account_write` [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| E7 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E8 | `_admit_invitation_caller` [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405) |
| E9 | `invitation_target` [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529) |
| E10 | `invitation_target` [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531) |
| E11 | `invitation_accept` [workspaces/routes.py:432-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L432-L435) |
| E12 | `_consume_google_enrollment` [workspaces/routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L158-L159) |
| E13 | `_consume_google_enrollment` [workspaces/routes.py:174-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L174-L182) |
| E14 | `lock_account_lifecycle` [auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318) |
| E15 | `lock_account_lifecycle` [auth/public.py:334-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L334-L339) |
| UC-OWN-15 | `useInviteRequests` [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |

> Coverage: the analysed code path for this use case is incomplete.
