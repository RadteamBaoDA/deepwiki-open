# UC-AUT-09: Change account password

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT-09 [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)
- Goal: The system creates/deletes Login Session. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)
- Actors: User (not determined) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)
- Trigger: Change password on screen:Password changed. Other sessions were signed out. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)
- Confidence: inferred [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

## Main Flow

1. User (not determined) opens screen:Password changed. Other sessions were signed out. and chooses "Change password". [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)
2. The system checks the new password minimum length, the authentication attempt limit, the authenticated session, the account state, the email identifier, the CSRF token and its expiry, and that the new password differs from the current password. [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
3. The system reads the Account Owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system creates or deletes Login Session records. [auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Too many authentication attempts". [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- The request is rejected with "Authentication required" when there is no login session, the session belongs to a different owner, or the session has expired. [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- If the condition is not met, the system shows "". [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- If the condition is not met, the system shows "". [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- The request is rejected with "CSRF token is invalid" when the CSRF cookie or submitted token fails validation or does not match the login session. [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- The request is rejected when the CSRF cookie or the submitted CSRF token is missing. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- The request is rejected when the CSRF token expiry time is in the past or beyond the configured CSRF maximum age. [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- The request fails with "CSRF protection is not configured" when no CSRF signing secret is configured. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- The request is rejected with "New password must differ from the current password" when the new password matches the current password. [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675)

## Postconditions

- The system creates or deletes Login Session records. [auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

## Business Rules

- BR-AUT-04: newpassword must be at least 12 characters. [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100)
- BR-AUT-05: next must be at least 12 characters. [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73)
- BR-AUT-27: A new password must differ from the current password, and the request is rejected with the message "New password must differ from the current password" if they match. [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675)
- BR-GEN-01: The condition of this rule could not be worded in business terms. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-39: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-45: The request is rejected with the message "Authentication required" when the session is missing, belongs to a different owner, or has expired as of the current UTC time. [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- BR-GEN-49: A request whose CSRF token is missing or does not match the session is rejected with the message "CSRF token is invalid". [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- BR-GEN-58: A CSRF token is rejected when its expiry time is already in the past or lies beyond the maximum allowed token age. [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-69: The condition of this rule could not be worded in business terms. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-73: A request is rejected when either the cookie or the submitted value is missing. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-78: CSRF protection must have a configured secret, otherwise the request fails with "CSRF protection is not configured". [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-85: The condition of this rule could not be worded in business terms. [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-94: The condition of this rule could not be worded in business terms. [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

## Screens

- screen:Password changed. Other sessions were signed out. [account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-fc749882) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

## Traceability

| Item | Code |
|---|---|
| S1 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
| S2 | — [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) |
| S3 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S4 | `change_password` [auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688) |
| E1 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E2 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E3 | `get_active_account` [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) |
| E4 | `get_active_account` [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) |
| E5 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E6 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E7 | `_valid_csrf` [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) |
| E8 | `_valid_csrf` [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) |
| E9 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E10 | `change_password` [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) |
| UC-AUT-09 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
