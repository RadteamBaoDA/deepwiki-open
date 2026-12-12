# Business Rules: Account and Session Management

## Rules

| Class | Rules |
|---|---|
| validation | 35 |
| calculation | 1 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-AUT-01 | Login identifier must be at most 320 characters long [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) | validation | api |  |
| BR-AUT-02 | Google start invitation token must be between 40 and 256 characters long [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) | validation | api |  |
| BR-AUT-03 | Google start invitation token must be between 40 and 256 characters long [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) | validation | api |  |
| BR-AUT-04 | Change password new password must be at least 12 characters long [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) | validation | api |  |
| BR-AUT-05 | Next must be at least 12 characters long [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) | validation | ui |  |
| BR-AUT-06 | Reauthenticate password must be between 1 and 128 characters long [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) | validation | api |  |
| BR-AUT-07 | Login password must be at least 1 characters long [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) | validation | api |  |
| BR-AUT-08 | Reauthenticate password must be between 1 and 128 characters long [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) | validation | api |  |
| BR-AUT-09 | Google start purpose must match the required format [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7) | validation | api |  |
| BR-AUT-10 | Rejected with "Google sign-in is not configured" when Google sign-in is not configured [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) | validation | — |  |
| BR-AUT-11 | Rejected with "CSRF token is invalid" when the request origin is not allowed or the CSRF token is invalid for the request (only when `body.purpose in {"login", "invitation"}`) [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) | validation | — |  |
| BR-AUT-12 | Rejected with "Authentication required" when no active account matches the session owner [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) | validation | — |  |
| BR-AUT-13 | Rejected with "Email or password is incorrect" when the email and password combination does not match an account [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) | validation | — |  |
| BR-AUT-14 | Rejected with "Authentication required" when the authentication session is missing [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) | validation | — |  |
| BR-AUT-15 | Rejected with "Use logout to end the current session" when the session identifier is a prefix of the caller's current session token hash [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) | validation | — |  |
| BR-AUT-16 | Rejected when the error is not a 409 conflict or the final attempt has been reached [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) | validation | — |  |
| BR-AUT-17 | Rejected with "invariant violated: existing_token must not be None" when no existing session token is present (only when `csrf_is_current`) [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) | validation | — |  |
| BR-AUT-18 | Rejected with "Google account is not linked" when the owner has no linked Google account [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) | validation | — |  |
| BR-AUT-19 | Rejected with "Too many authentication attempts" when a positive remaining lock time is reported for the login attempt lock [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) | validation | — |  |
| BR-AUT-20 | Rejected with "Session not found" when the session identifier is not exactly 16 characters long [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) | validation | — |  |
| BR-AUT-21 | Rejected with "Session not found" when the session revocation changes no rows [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) | validation | — |  |
| BR-AUT-22 | Rejected with "Origin is not allowed" when the origin is not allowed [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312) | validation | — |  |
| BR-AUT-23 | Rejected with "CSRF token is invalid" when the CSRF token fails validation against the cookie or does not match the session's CSRF proof [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) | validation | — |  |
| BR-AUT-24 | Rejected with "CSRF token is invalid" when the CSRF cookie and submitted CSRF token fail validation [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) | validation | — |  |
| BR-AUT-25 | Rejected with "Password is incorrect" when the current password does not verify against the owner's stored password hash [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) | validation | — |  |
| BR-AUT-26 | Rejected with "Cannot remove the last sign-in method" when the owner has no password set, so removing the Google link would leave no sign-in method [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) | validation | — |  |
| BR-AUT-27 | Rejected with "Authentication required" when no session token is supplied [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) | validation | — |  |
| BR-AUT-28 | Rejected with "Authentication required" when more time has passed since the session was last seen than the configured idle limit in hours (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`) [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) | validation | — |  |
| BR-AUT-29 | Rejected with "Email or password is incorrect" when the owner cannot be found, the password does not match, or the owner has no active account under the current multi-workspace setting [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) | validation | — |  |
| BR-AUT-30 | Rejected with "_PASSWORD_INCORRECT" when the owner cannot be found or the supplied password does not match the owner's stored password [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) | validation | — |  |
| BR-AUT-31 | Rejected with "Invitation enrollment requires anonymous bearer proof" when a session cookie is present or the invitation token is missing (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) | validation | — |  |
| BR-AUT-32 | Rejected with "Authentication required" when the session is missing, or its expiry time is at or before the current time [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) | validation | — |  |
| BR-AUT-33 | Rejected with "Invitation acceptance is not enabled" when the multi-workspace feature is not enabled (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) | validation | — |  |
| BR-AUT-34 | Rejected with "Authentication is temporarily unavailable" when the binding is not stored [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) | validation | — |  |
| BR-AUT-35 | Rejected with "New password must differ from the current password" when the new password is the same as the current password [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) | validation | — |  |
| BR-AUT-36 | Delay is calculated as the minimum of 2 raised to the power of (failures minus _LOGIN_FREE_FAILURES) and _LOGIN_MAX_BACKOFF_SECONDS. [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) | calculation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-AUT-01 | `LoginRequest.identifier (max_length)` [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) |
| BR-AUT-02 | `GoogleStartRequest.invitation_token (max_length)` [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) |
| BR-AUT-03 | `GoogleStartRequest.invitation_token (min_length)` [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) |
| BR-AUT-04 | `ChangePasswordRequest.newPassword (min_length)` [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) |
| BR-AUT-05 | `next (min_length)` [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) |
| BR-AUT-06 | `ReauthenticateRequest.password (max_length)` [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) |
| BR-AUT-07 | `LoginRequest.password (min_length)` [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) |
| BR-AUT-08 | `ReauthenticateRequest.password (min_length)` [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) |
| BR-AUT-09 | `GoogleStartRequest.purpose (pattern)` [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7) |
| BR-AUT-10 | `rule.guard:google_start:716` [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) |
| BR-AUT-11 | `rule.guard:google_start:719` [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) |
| BR-AUT-12 | `account_session.account_inactive` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| BR-AUT-13 | `guard:_login_verify:372` [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) |
| BR-AUT-14 | `rule.guard:google_start:737` [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) |
| BR-AUT-15 | `current_session_revoke_block` [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) |
| BR-AUT-16 | `retry_rethrow` [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) |
| BR-AUT-17 | `guard:invariant-existing-token` [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) |
| BR-AUT-18 | `guard:identity-missing` [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) |
| BR-AUT-19 | `_login_precheck:lock` [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) |
| BR-AUT-20 | `session_id_length` [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) |
| BR-AUT-21 | `session_not_deleted` [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) |
| BR-AUT-22 | `authorize_owner_write.origin_denied`, `guard:core/auth/routes.py:311`, `require_account_write.origin_denied` [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312) [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) |
| BR-AUT-23 | `authorize_owner_write.csrf_invalid`, `require_account_write.csrf_invalid` [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| BR-AUT-24 | `guard:core/auth/routes.py:315` [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) |
| BR-AUT-25 | `guard:core/auth/routes.py:670` [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) |
| BR-AUT-26 | `guard:last-sign-in-method` [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) |
| BR-AUT-27 | `account_session.token_missing` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| BR-AUT-28 | `account_session.idle_timeout` [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| BR-AUT-29 | `guard:_login_verify:392` [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) |
| BR-AUT-30 | `password_incorrect_reauth` [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) |
| BR-AUT-31 | `rule.guard:google_start:727` [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) |
| BR-AUT-32 | `account_session.row_missing_or_expired` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| BR-AUT-33 | `rule.guard:google_start:726` [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) |
| BR-AUT-34 | `rule.guard:google_start:763` [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) |
| BR-AUT-35 | `password_must_differ` [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) |
| BR-AUT-36 | `_login_record:backoff_delay` [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) |
