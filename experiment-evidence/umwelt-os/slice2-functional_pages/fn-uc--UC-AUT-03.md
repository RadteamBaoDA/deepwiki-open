# UC-AUT-03: Unlink Google sign-in from account

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT-03 [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
- Goal: Remove the Google sign-in link from an owner account while keeping the owner able to sign in another way. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
- Actors: External client [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
- Trigger: POST /api/v1/auth/google/unlink [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
- Confidence: inferred [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

## Preconditions

- No precondition found in code. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

## Main Flow

1. An external client submits a request to remove the Google sign-in link from an owner account. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
2. The system reads the current login session for the request. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483)
3. The system checks that allows the action (Authentication required; account_id != 1 and not multi_workspace_enabled; owner is None or owner.account_state != "active" or not owner.password_hash or owner.default_workspace_id is None; Invalid email identifier; CSRF token is invalid; not cookie or not submitted; expires_at &lt;= now or expires_at &gt; now + CSRF_MAX_AGE_SECONDS; CSRF protection is not configured; Reauthentication required; Google account is not linked; Cannot remove the last sign-in method). [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
4. The system reads the Account Owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system deletes the Google Sign-In Link from the owner's identity. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

## Alternative and Exception Flows

- Authentication required: the login session is missing, belongs to a different owner, or has expired. [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- The account is not account 1 and the multi-workspace rollout is not enabled, so the request is not allowed. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- If the condition is not met, the system shows "". [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- Invalid email identifier: the email is longer than 320 characters, does not contain exactly one @, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- CSRF token is invalid: the submitted token does not match the CSRF cookie or the token stored for the login session. [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- The CSRF cookie or the submitted CSRF token is missing. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- The CSRF token's expiry time has already passed or is set further ahead than the allowed maximum age. [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- CSRF protection is not configured because no signing secret is available. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- Reauthentication required: the owner has not confirmed their password within the last 5 minutes. [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- Google account is not linked: no Google sign-in link exists for this owner. [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
- Cannot remove the last sign-in method: the owner has no password, so removing Google sign-in would leave no way to sign in. [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)

## Postconditions

- The system deletes the Google Sign-In Link from the owner's identity. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

## Business Rules

- BR-AUT-05: The message 'Reauthentication required' is shown when the authentication age is missing, negative, or greater than 5 minutes. [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- BR-AUT-10: Sign-in is rejected with the message "Google account is not linked" when no Google identity is linked to the account. [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
- BR-AUT-16: A user cannot remove their last sign-in method, so the request fails with 'Cannot remove the last sign-in method' when no password is set. [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)
- BR-GEN-01: The condition of this rule could not be worded in business terms. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-104: A request that is missing either the cookie or the submitted value is rejected. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-109: The condition of this rule could not be worded in business terms. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-117: The operation is refused when the owner is missing, not active, has no password, or has no default workspace. [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-55: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-62: Requests are rejected with 'Authentication required' when the session is missing, belongs to another owner, or has expired at the current UTC time. [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- BR-GEN-66: When CSRF checking is enabled, a request whose CSRF token fails validation or does not match the session's stored token is rejected with the message "CSRF token is invalid". [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- BR-GEN-72: A CSRF token is invalid if its expiry time is already past or lies beyond the configured maximum CSRF token age from now. [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-93: The condition of this rule could not be worded in business terms. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)

## Test Scenarios

- [Test Scenarios: AuthSession](fn-tests--cap-fc749882) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| S2 | `_lock_auth_session` [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) |
| S3 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S5 | `google_unlink` [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148) |
| E1 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E2 | `get_active_account` [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) |
| E3 | `get_active_account` [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) |
| E4 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E5 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E6 | `_valid_csrf` [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) |
| E7 | `_valid_csrf` [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) |
| E8 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E9 | `_require_recent_reauthentication` [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| E10 | `google_unlink` [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) |
| E11 | `google_unlink` [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) |
| UC-AUT-03 | `google_unlink` [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
