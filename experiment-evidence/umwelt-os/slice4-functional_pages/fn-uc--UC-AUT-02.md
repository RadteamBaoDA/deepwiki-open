# UC-AUT-02: Start Google sign-in

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT-02 [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)
- Goal: Allow an external client to begin a Google sign-in or invitation flow only after the system confirms that the request is valid, allowed, and within its rate limits. [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)
- Actors: External client [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)
- Trigger: POST /api/v1/auth/google/start [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)
- Confidence: inferred [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)

> Note: +7 more in the rule catalogue [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)

## Main Flow

1. The External client sends a Google sign-in start request. [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)
2. The system validates the invitation token length and the format of the requested purpose. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)
3. The system checks Google sign-in configuration, CSRF protection, origin, rate limits, invitation rules, authentication state, account state, and email format before it continues. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)
4. The system reads the Account Owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)

## Alternative and Exception Flows

- The system rejects the request with "Google sign-in is not configured" when Google sign-in is not set up. [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717)
- The system rejects the request with "CSRF token is invalid" when the origin is allowed but the CSRF token check fails for a login or invitation purpose. [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722)
- The system treats the CSRF token as invalid when the CSRF cookie or the submitted token is missing. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- The system treats the CSRF token as invalid when its expiry time has already passed or is later than the allowed maximum age from now. [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- The system rejects the request with "CSRF protection is not configured" when no CSRF signing secret is set. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- The system rejects the request with "Too many authentication attempts" when attempts from one address exceed 5, or when non-login attempts exceed 20 globally. [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- The system rejects an invitation request with "Invitation acceptance is not enabled" when multi-workspace support is not enabled. [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726)
- The system rejects an invitation request with "Invitation enrollment requires anonymous bearer proof" when a session cookie is present or the invitation token is missing. [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730)
- The system rejects the request with "Origin is not allowed" when the origin is not permitted. [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178)
- The system rejects the request with "Authentication required" when no token is provided. [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- The system rejects the request with "Authentication required" when the session record does not exist or has expired. [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
- The system rejects the request with "Authentication required" when the session has been idle longer than the allowed idle hours. [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- The system does not serve any account other than account 1 unless the multi-workspace rollout flag is enabled. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- If the condition is not met, the system shows "". [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- The system rejects the request with "Invalid email identifier" when the normalized email is longer than 320 characters, does not contain exactly one @, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)

## Business Rules

- BR-AUT-02: invitationtoken must be at most 256 characters. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8)
- BR-AUT-03: invitationtoken must be at least 40 characters. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8)
- BR-AUT-06: The condition of this rule could not be worded in business terms. [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)
- BR-AUT-07: Sign-in is rejected with the message "Google sign-in is not configured" when Google sign-in is not set up in the system settings. [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717)
- BR-AUT-08: The request is rejected with the message "CSRF token is invalid" when the origin is permitted and the CSRF token validation applies. [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722)
- BR-AUT-10: The request is rejected with the message "Reauthentication required" when the session age is unknown, negative, or greater than 5 minutes. [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- BR-AUT-11: Requests without an authenticated session are rejected with the message "Authentication required". [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737)
- BR-AUT-19: "Origin is not allowed" is returned when the request origin is not permitted by the configured settings. [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178)
- BR-AUT-20: "CSRF token is invalid" is returned when the token fails validation or does not match the stored session token. [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185)
- BR-AUT-24: Invitation enrollment is rejected with "Invitation enrollment requires anonymous bearer proof" when a session cookie is present or no invitation token is supplied. [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730)
- BR-AUT-25: The condition of this rule could not be worded in business terms. [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726)
- BR-AUT-26: When the authentication record is stored, the system responds with the message 'Authentication is temporarily unavailable.' [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764)
- BR-GEN-01: The condition of this rule could not be worded in business terms. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-38: The request is rejected with the message "Authentication required" when no account is found. [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)
- BR-GEN-39: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-45: The request is rejected with the message "Authentication required" when the session is missing, belongs to a different owner, or has expired as of the current UTC time. [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- BR-GEN-49: A request whose CSRF token is missing or does not match the session is rejected with the message "CSRF token is invalid". [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- BR-GEN-58: A CSRF token is rejected when its expiry time is already in the past or lies beyond the maximum allowed token age. [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-69: The condition of this rule could not be worded in business terms. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-73: A request is rejected when either the cookie or the submitted value is missing. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-78: CSRF protection must have a configured secret, otherwise the request fails with "CSRF protection is not configured". [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-79: Requests without a token are rejected with the message "Authentication required". [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
- BR-GEN-80: A session that has been idle longer than the permitted number of idle hours is rejected with "Authentication required". [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
- BR-GEN-85: The condition of this rule could not be worded in business terms. [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-94: The condition of this rule could not be worded in business terms. [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- BR-GEN-96: A request is rejected with "Authentication required" when the session record is missing or has expired at the current time. [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-fc749882) [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)

## Open Questions

- +7 more in the rule catalogue [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| S2 | — [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7) |
| S3 | — [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7) [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| E1 | `google_start` [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) |
| E2 | `google_start` [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) |
| E3 | `_valid_csrf` [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) |
| E4 | `_valid_csrf` [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) |
| E5 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E6 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E7 | `google_start` [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) |
| E8 | `google_start` [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) |
| E9 | `require_account_write` [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) |
| E10 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| E11 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| E12 | `_account_session` [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| E13 | `get_active_account` [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) |
| E14 | `get_active_account` [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80) |
| E15 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| UC-AUT-02 | `google_start` [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
