# UC-AUT-01: Verify current account session

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT-01 [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)
- Goal: The system updates Login Session. [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)
- Actors: External client [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)
- Trigger: GET /api/v1/auth/session [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)
- Confidence: inferred [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)

## Preconditions

- No precondition found in code. [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)

## Main Flow

1. The external client requests the status of its current session. [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)
2. The system checks account eligibility, email format, session expiry, CSRF configuration, and CSRF token validity. [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
3. The system reads the account owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system updates the login session record. [auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)

## Alternative and Exception Flows

- No session token is presented, so the request is rejected with "Authentication required". [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- The session record is missing or has expired, so the request is rejected with "Authentication required". [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- The session has been idle for longer than the allowed idle period, so the request is rejected with "Authentication required". [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- The account is not Account 1 and multi-workspace access is not enabled, so no account is returned. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- If the condition is not met, the system shows "". [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- The email identifier exceeds 320 characters, does not contain exactly one @ sign, or contains whitespace, so the request is rejected with "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- The account cannot be found, so the request is rejected with "Authentication required". [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)
- The CSRF cookie or the submitted CSRF token is missing. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- The CSRF token's expiry time has already passed or is later than the allowed maximum age. [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- The CSRF signing secret is not configured, so the request fails with "CSRF protection is not configured". [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- The existing CSRF token is missing where one is required, so the system stops with "invariant violated: existing_token must not be None". [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175)
- The auth session is missing, belongs to a different owner, or has expired, so the request is rejected with "Authentication required". [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- The CSRF token fails validation or does not match the stored session token, so the request is rejected with "CSRF token is invalid". [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- A conflict response is retried after a short pause, and the error is raised only when the final attempt also fails. [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566)

## Postconditions

- The system updates the login session record. [auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)

## Business Rules

- BR-AUT-08: A request is retried after a 409 response only while attempts remain, and any other status code or reaching the final attempt ends the retrying. [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566)
- BR-AUT-09: When the existing token is absent, the system raises the error 'invariant violated: existing_token must not be None'. [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175)
- BR-GEN-01: The condition of this rule could not be worded in business terms. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-104: A request is refused when either the cookie or the submitted value is missing. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-109: The condition of this rule could not be worded in business terms. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-111: A request without a token is rejected with "Authentication required". [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- BR-GEN-112: A session is treated as expired with "Authentication required" once it has been idle for longer than the permitted idle period in hours. [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- BR-GEN-117: Activation requires an active owner who has a password set and a default workspace assigned. [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-131: An operation is rejected with the message "Authentication required" when the session is missing or has expired at the current time. [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- BR-GEN-54: Requests without an authenticated account are rejected with "Authentication required". [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)
- BR-GEN-55: Accounts other than account 1 cannot be used unless multiple workspaces are enabled. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-62: The session must exist, belong to the specified owner, and not be expired as of the current UTC time, otherwise the request is rejected with "Authentication required". [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- BR-GEN-66: A request is rejected with the message 'CSRF token is invalid' when CSRF checking is enabled and the token fails validation or does not match the session's stored CSRF hash. [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- BR-GEN-72: A CSRF token is rejected when its expiry is already in the past or lies beyond the configured CSRF maximum age from now. [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-93: An email identifier is rejected as "Invalid email identifier" if it is longer than 320 characters, does not contain exactly one @ symbol, or contains any whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-fc749882) [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| S2 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) |
| S3 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S4 | `auth_session` [auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) |
| E1 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| E2 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| E3 | `_account_session` [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| E4 | `get_active_account` [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) |
| E5 | `get_active_account` [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) |
| E6 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E7 | `_account_session` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| E8 | `_valid_csrf` [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) |
| E9 | `_valid_csrf` [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) |
| E10 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E11 | `auth_session` [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) |
| E12 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E13 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E14 | `_lock_owner_session_retrying` [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) |
| UC-AUT-01 | `auth_session` [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
