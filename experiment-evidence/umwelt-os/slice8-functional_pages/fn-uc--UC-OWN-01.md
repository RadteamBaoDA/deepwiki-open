# UC-OWN-01: Create the first owner account

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-01 [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
- Goal: Establish the initial owner account on first run through a protected setup request that does not issue a session. [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
- Actors: External client [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
- Trigger: POST /api/v1/auth/setup [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
- Confidence: inferred [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Main Flow

1. The external client submits the first-run owner setup request. [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
2. The system validates the password and display name, confirming that the display name passes its custom check and is at most 200 characters long, and that the password is at least 12 and at most 128 characters long. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
3. The system checks that the request is well formed. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
4. The system checks that owner setup is configured and stops the request if it is not. [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
5. The system checks that the origin of the request is allowed by the settings. [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262)
6. The system checks that the supplied setup token matches the configured setup token. [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264)
7. The system creates the owner account. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

## Alternative and Exception Flows

- The request is rejected with "Owner setup is not configured" when no setup token is configured. [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
- The request is rejected with "Origin is not allowed" when its origin is not permitted by the settings. [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262)
- The request is rejected with "Setup token is invalid" when the setup token is missing or does not match the configured token. [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264)
- The request is rejected with "CSRF token is invalid" when the CSRF token does not match the CSRF cookie and the settings. [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267)
- The request is rejected with "CSRF protection is not configured" when no CSRF signing secret is configured. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- The request is rejected with "Too many authentication attempts" when the address has more than 5 attempts, or when there are more than 20 attempts overall for an action other than login. [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- The owner creation is rejected with "A real password hash is required" when no password hash is provided. [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49)
- The request is rejected with "Password must contain 12 to 128 characters" when the password length is outside that range. [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370)

## Postconditions

- The system creates the owner account. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

## Business Rules

- BR-GEN-50: Rejected when the CSRF cookie expiry is not in the future or is more than the configured CSRF maximum age ahead of now [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-57: Rejected when the CSRF cookie or the submitted CSRF token is missing [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-62: Rejected with "CSRF protection is not configured" when the CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-70: Rejected with "Too many authentication attempts" when the per-address authentication attempt count is greater than 5, or the action is not login and the global attempt count is greater than 20 [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- BR-GEN-82: Account Owner account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-83: Account Owner email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-85: Account Owner id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-01: Setup display name must pass its custom check [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)
- BR-OWN-02: Setup display name must be at most 200 characters long [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
- BR-OWN-03: Setup password must be between 12 and 128 characters long [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35)
- BR-OWN-04: Setup password must be between 12 and 128 characters long [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35)
- BR-OWN-05: Rejected with "Origin is not allowed" when the request origin is not allowed [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262)
- BR-OWN-06: Rejected with "CSRF token is invalid" when the CSRF token is invalid for the request cookie [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267)
- BR-OWN-07: Rejected with "Owner setup is not configured" when no setup token is configured on the server [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
- BR-OWN-08: Rejected with "A real password hash is required" when the supplied password hash is empty [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49)
- BR-OWN-09: Rejected with "Setup token is invalid" when the setup token is missing or does not match the configured setup token [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264)

## Test Scenarios

- [Test Scenarios: First-run owner setup and account authentication](fn-tests--cap-9056fbe1) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| S2 | — [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| S3 | — [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| S4 | `create_owner` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| S5 | `create_owner` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| S6 | `create_owner` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
| S7 | `provision_bootstrap_account_in_uow` [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) |
| E1 | `create_owner` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| E2 | `create_owner` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| E3 | `create_owner` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
| E4 | `create_owner` [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) |
| E5 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E6 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E7 | `provision_bootstrap_account_in_uow` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| E8 | `recover_bootstrap_account_in_uow` [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370) |
| UC-OWN-01 | `create_owner` [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
