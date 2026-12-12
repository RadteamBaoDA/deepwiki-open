# UC-AUT-05: Authenticate owner sign-in with password

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT-05 [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)
- Goal: Let an owner sign in with a password and receive an authenticated login session. [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)
- Actors: External client [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)
- Trigger: POST /api/v1/auth/login [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)
- Confidence: inferred [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)

## Main Flow

1. The external client submits a login request. [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)
2. The system checks that the identifier is at most 320 characters long and the password is at least 1 character long. [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62)
3. The system checks the format of the login request. [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62)
4. The system checks that the CSRF protection cookie and the submitted token are both present and valid. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
5. The system checks that the CSRF protection cookie has not expired and is not set beyond the allowed maximum age. [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
6. The system checks whether the attempt counts for the address or globally exceed the allowed limits for authentication attempts. [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
7. The system reads the owner record that matches the identifier. [auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366)
8. The system creates a new login session for the owner. [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)
9. The system calculates the delay before the next login attempt is allowed. [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226)

## Alternative and Exception Flows

- If CSRF protection is not configured, the system stops the login and reports "CSRF protection is not configured". [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- If too many login attempts come from the address or the global attempt limit is exceeded, the system rejects the login with the message "Too many authentication attempts". [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- If the condition is not met, the system shows "Too many authentication attempts". [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)
- If the identifier is longer than 320 characters, does not contain exactly one @ sign, or contains whitespace, the system rejects it with the message "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If no account matches the identifier or the password does not match, the system rejects the login with the message "Email or password is incorrect". [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373)
- If the condition is not met, the system shows "Email or password is incorrect". [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402)
- If the password is not between 12 and 128 characters, the system rejects it with the message "Password must contain 12 to 128 characters". [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370)

## Postconditions

- The system creates a new login session for the owner. [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

## Business Rules

- BR-AUT-01: Login identifier must be at most 320 characters long [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63)
- BR-AUT-07: Login password must be at least 1 characters long [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62)
- BR-AUT-13: Rejected with "Email or password is incorrect" when no account is found for the login or the password does not match [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373)
- BR-AUT-19: Rejected with "Too many authentication attempts" when the remaining count is an integer greater than 0 [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)
- BR-AUT-27: Rejected with "Email or password is incorrect" when no owner is found, the password does not match, or no active account is returned, where the state must be 'active' [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402)
- BR-AUT-34: Logging in applies a calculation with no further details specified. [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226)
- BR-GEN-01: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-36: Rejected when the account ID is not 1 and multiple workspaces are not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-50: Rejected when the expiry time is not in the future or is more than the CSRF maximum age beyond the current time [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-55: Rejected with "Invalid email identifier" when the normalized email address is longer than 320 characters, or does not contain exactly one '@', or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-57: Rejected when the cookie is missing or the submitted value is missing [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-62: Rejected with "CSRF protection is not configured" when no secret is configured [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-64: Rejected when no owner is found, the owner's account state is not 'active', the owner has no password set, or the owner has no default workspace, where the state must be 'active' [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-70: Rejected with "Too many authentication attempts" [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- BR-GEN-82: Owner account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-83: Owner email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-85: Owner id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-fc749882) [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)

## Traceability

| Item | Code |
|---|---|
| S1 | `login` [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| S2 | — [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) |
| S3 | — [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) |
| S4 | `_valid_csrf` [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) |
| S5 | `_valid_csrf` [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) |
| S6 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| S7 | `_login_verify` [auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S8 | `_login_verify` [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) |
| S9 | `_login_record` [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) |
| E1 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E2 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E3 | `_login_precheck` [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) |
| E4 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E5 | `_login_verify` [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) |
| E6 | `_login_verify` [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) |
| E7 | `recover_bootstrap_account_in_uow` [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370) |
| UC-AUT-05 | `login` [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
