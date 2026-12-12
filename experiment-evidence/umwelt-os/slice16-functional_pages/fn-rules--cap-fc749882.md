# Business Rules: Account authentication and session management

## Rules

| Class | Rules |
|---|---|
| validation | 29 |
| calculation | 1 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-AUT-01 | Login identifier must be at most 320 characters long [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) | validation | api |  |
| BR-AUT-02 | Google start invitation token must be between 40 and 256 characters long [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) | validation | api |  |
| BR-AUT-03 | Google start invitation token must be between 40 and 256 characters long [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) | validation | api |  |
| BR-AUT-04 | Reauthenticate password must be between 1 and 128 characters long [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) | validation | api |  |
| BR-AUT-05 | Login password must be at least 1 characters long [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) | validation | api |  |
| BR-AUT-06 | Reauthenticate password must be between 1 and 128 characters long [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) | validation | api |  |
| BR-AUT-07 | Google start purpose must match the required format [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7) | validation | api |  |
| BR-AUT-08 | Rejected with "Google sign-in is not configured" when Google sign-in is not configured [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) | validation | — |  |
| BR-AUT-09 | Rejected with "CSRF token is invalid" when the origin is not allowed or the CSRF token is invalid (only when `body.purpose in {"login", "invitation"}`) [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) | validation | — |  |
| BR-AUT-10 | Rejected with "Authentication required" when the account lookup returns no account for the session [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) | validation | — |  |
| BR-AUT-11 | Rejected with "Email or password is incorrect" when the account id is missing or the password does not match [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) | validation | — |  |
| BR-AUT-12 | Rejected with "Authentication required" when the authenticated session is missing [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) | validation | — |  |
| BR-AUT-13 | Rejected with "Use logout to end the current session" when the requested session ID is a prefix of the caller's current session identifier [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) | validation | — |  |
| BR-AUT-14 | Rejected when the error is not a 409 conflict or the final attempt has been reached [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) | validation | — |  |
| BR-AUT-15 | Rejected with "invariant violated: existing_token must not be None" when no existing session token is present to validate the current CSRF token against (only when `csrf_is_current`) [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) | validation | — |  |
| BR-AUT-16 | Rejected with "Too many authentication attempts" when the login attempt lock for this identifier still has remaining time [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) | validation | — |  |
| BR-AUT-17 | Rejected with "Session not found" when the session identifier is not exactly 16 characters long [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) | validation | — |  |
| BR-AUT-18 | Rejected with "Session not found" when the revocation removes zero sessions [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) | validation | — |  |
| BR-AUT-19 | Rejected with "Origin is not allowed" when the request origin is not allowed [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312) | validation | — |  |
| BR-AUT-20 | Rejected with "CSRF token is invalid" when the CSRF cookie does not validate against the submitted token, or the submitted token does not match the session-bound CSRF proof [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) | validation | — |  |
| BR-AUT-21 | Rejected with "CSRF token is invalid" when the CSRF cookie does not validate against the submitted CSRF token [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) | validation | — |  |
| BR-AUT-22 | Rejected with "Authentication required" when no authentication token is presented [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) | validation | — |  |
| BR-AUT-23 | Rejected with "Authentication required" when the session has been idle for more than the configured session idle hours (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`) [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) | validation | — |  |
| BR-AUT-24 | Rejected with "Email or password is incorrect" when the owner is missing, the password does not match, or no active account is found for the owner [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) | validation | — |  |
| BR-AUT-25 | Rejected with "Password is incorrect" when the owner is missing or the password does not match the stored password [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) | validation | — |  |
| BR-AUT-26 | Rejected with "Invitation enrollment requires anonymous bearer proof" when a session cookie is present or no invitation token is supplied (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) | validation | — |  |
| BR-AUT-27 | Rejected with "Authentication required" when the session is not found, or its expiry is at or before the current time [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) | validation | — |  |
| BR-AUT-28 | Rejected with "Invitation acceptance is not enabled" when multi-workspace is not enabled (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) | validation | — |  |
| BR-AUT-29 | Rejected with "Authentication is temporarily unavailable" when the binding is not stored [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) | validation | — |  |
| BR-AUT-30 | Delay is 2 raised to the number of failures beyond the free failure allowance, capped at the maximum backoff seconds [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) | calculation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-AUT-01 | `LoginRequest.identifier (max_length)` [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) |
| BR-AUT-02 | `GoogleStartRequest.invitation_token (max_length)` [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) |
| BR-AUT-03 | `GoogleStartRequest.invitation_token (min_length)` [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) |
| BR-AUT-04 | `ReauthenticateRequest.password (max_length)` [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) |
| BR-AUT-05 | `LoginRequest.password (min_length)` [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) |
| BR-AUT-06 | `ReauthenticateRequest.password (min_length)` [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) |
| BR-AUT-07 | `GoogleStartRequest.purpose (pattern)` [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7) |
| BR-AUT-08 | `rule.guard:google_start:716` [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) |
| BR-AUT-09 | `rule.guard:google_start:719` [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) |
| BR-AUT-10 | `account_session.account_inactive` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| BR-AUT-11 | `guard:_login_verify:372` [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) |
| BR-AUT-12 | `rule.guard:google_start:737` [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) |
| BR-AUT-13 | `current_session_revoke_block` [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) |
| BR-AUT-14 | `retry_rethrow` [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) |
| BR-AUT-15 | `guard:invariant-existing-token` [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) |
| BR-AUT-16 | `_login_precheck:lock` [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) |
| BR-AUT-17 | `session_id_length` [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) |
| BR-AUT-18 | `session_not_deleted` [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) |
| BR-AUT-19 | `authorize_owner_write.origin_denied`, `guard:core/auth/routes.py:311`, `require_account_write.origin_denied` [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312) [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) |
| BR-AUT-20 | `authorize_owner_write.csrf_invalid`, `require_account_write.csrf_invalid` [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| BR-AUT-21 | `guard:core/auth/routes.py:315` [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) |
| BR-AUT-22 | `account_session.token_missing` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| BR-AUT-23 | `account_session.idle_timeout` [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| BR-AUT-24 | `guard:_login_verify:392` [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) |
| BR-AUT-25 | `password_incorrect_reauth` [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) |
| BR-AUT-26 | `rule.guard:google_start:727` [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) |
| BR-AUT-27 | `account_session.row_missing_or_expired` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| BR-AUT-28 | `rule.guard:google_start:726` [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) |
| BR-AUT-29 | `rule.guard:google_start:763` [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) |
| BR-AUT-30 | `_login_record:backoff_delay` [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) |
