# UC-OWN-01: Create owner Share document

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-01 [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)
- Goal: The system creates Share document. [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)
- Actors: Any authenticated user [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)
- Trigger: Create owner [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)
- Side effects (conditional): Workspace, WorkspaceMembership [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)
- Confidence: inferred [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)

## Main Flow

1. Any authenticated user opens and chooses "Create owner". [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)
2. The system checks the incoming request. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
3. The system checks that the request does not break this rule: Owner setup is not configured. [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
4. The system checks that the request origin and settings allow the origin. [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262)
5. The system checks that the submitted setup token matches the configured token. [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264)
6. The system creates the Share document. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)
7. The system may create the Workspace and WorkspaceMembership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)

## Alternative and Exception Flows

- If CSRF protection is not configured, the system stops the request with "CSRF protection is not configured". [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- If the condition is not met, the system shows "Owner setup is not configured". [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
- If the origin is not allowed, the system stops the request with "Origin is not allowed". [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262)
- If the setup token is missing or does not match, the system stops the request with "Setup token is invalid". [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264)
- If the CSRF token is invalid, the system stops the request with "CSRF token is invalid". [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267)
- If too many authentication attempts were made, the system stops the request with "Too many authentication attempts". [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- If no real password hash is provided, the system stops the setup with "A real password hash is required". [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49)
- The setup page shows "Passwords do not match." when the password and confirmation differ. [setup/page.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L42-L42)
- The setup page shows "Enter the setup token." when the setup token is missing. [setup/page.tsx:82-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L82-L86)
- The setup page shows "Use at least 12 characters." when the password is too short. [setup/page.tsx:101-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L101-L105)
- If the request fails, the system shows "Setup could not be completed.". [setup/page.tsx:122-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L122-L126)
- The setup page shows "Passwords do not match." when the password and confirmation differ. [setup/page.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L42-L42)
- The setup page shows "Enter the setup token." when the setup token is missing. [setup/page.tsx:82-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L82-L86)
- The setup page shows "Use at least 12 characters." when the password is too short. [setup/page.tsx:101-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L101-L105)
- If the request fails, the system shows "Setup could not be completed.". [setup/page.tsx:122-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L122-L126)

## Postconditions

- The system creates the Share document. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)
- The system may create the Workspace and WorkspaceMembership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)

## Business Rules

- BR-GEN-1408: Rejected when the expiry time is at or before now, or is later than now plus the CSRF maximum age in seconds [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-143: Reject control characters or names over 80 characters [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)
- BR-GEN-2047: Rejected when the cookie is missing or the submitted value is missing [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-2362: Rejected with "CSRF protection is not configured" when no secret is provided [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-2556: Rejected with "Too many authentication attempts" [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- BR-OWN-04: Setup.passwordMismatch [setup/page.tsx:30-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L30-L33)
- BR-OWN-07: Your name (optional) must be at most 200 characters long [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
- BR-OWN-12: Current password must be between MIN_PASSWORD and 128 characters long [account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102) [setup/page.tsx:26-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L26-L26)
- BR-OWN-14: Setup password must be between 12 and 128 characters long [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35)
- BR-OWN-15: Invite.passwordShort [invite/invite-accept.tsx:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L264-L264) [setup/page.tsx:26-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L26-L26)
- BR-OWN-17: Setup password must be between 12 and 128 characters long [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35)
- BR-OWN-24: Setup token is required [setup/page.tsx:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L25-L25)
- BR-OWN-42: Rejected with "Origin is not allowed" when the origin is not allowed [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) [workspaces/routes.py:394-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L394-L395)
- BR-OWN-43: Rejected with "CSRF token is invalid" when the CSRF cookie and the submitted CSRF token do not validate against each other [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) [workspaces/routes.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L404-L405)
- BR-OWN-75: Rejected with "Owner setup is not configured" when the configured token is missing, with the state owner and the role owner [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
- BR-OWN-88: Rejected with "A real password hash is required" when no password hash is provided [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49)
- BR-OWN-94: Rejected with "Setup token is invalid" when the setup token is missing, or it does not match the configured token [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264)

## Test Scenarios

- [Test Scenarios: Workspace knowledge capture and grounded chat](fn-tests--cap-9056fbe1) [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)

## Traceability

| Item | Code |
|---|---|
| S1 | `SetupPage` [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
| S2 | — [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| S3 | `create_owner` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| S4 | `create_owner` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| S5 | `create_owner` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
| S6 | `provision_bootstrap_account_in_uow` [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) |
| S7 | `provision_default_workspace_in_uow` [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156) |
| E1 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E2 | `create_owner` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| E3 | `create_owner` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| E4 | `create_owner` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
| E5 | `create_owner` [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) |
| E6 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E7 | `provision_bootstrap_account_in_uow` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| E8 | `SetupPage` [setup/page.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L42-L42) |
| E9 | `SetupPage` [setup/page.tsx:82-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L82-L86) |
| E10 | `SetupPage` [setup/page.tsx:101-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L101-L105) |
| E11 | `SetupPage` [setup/page.tsx:122-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L122-L126) |
| E12 | `SetupPage` [setup/page.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L42-L42) |
| E13 | `SetupPage` [setup/page.tsx:82-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L82-L86) |
| E14 | `SetupPage` [setup/page.tsx:101-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L101-L105) |
| E15 | `SetupPage` [setup/page.tsx:122-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L122-L126) |
| UC-OWN-01 | `SetupPage` [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
