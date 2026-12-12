# Business Rules: Account authentication and session management

## Rules

| Class | Rules |
|---|---|
| validation | 16 |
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
| BR-AUT-09 | Rejected with "Email or password is incorrect" when the email matches no account or the password does not match [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) | validation | — |  |
| BR-AUT-10 | Rejected with "Use logout to end the current session" when the session id identifies the current session [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) | validation | — |  |
| BR-AUT-11 | Rejected when the failure is not a 409 conflict or the final retry attempt has been reached [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) | validation | — |  |
| BR-AUT-12 | Rejected with "The request could not be completed" (HTTP 500) when there is no existing token to reuse (only when `csrf_is_current`) [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) | validation | — |  |
| BR-AUT-13 | Rejected with "Session not found" when the session identifier is not exactly 16 characters long [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) | validation | — |  |
| BR-AUT-14 | Rejected with "Invitation enrollment requires anonymous bearer proof" when a session cookie is present or the invitation token is missing (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) | validation | — |  |
| BR-AUT-15 | Rejected with "Invitation acceptance is not enabled" when multi-workspace support is not enabled (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) | validation | — |  |
| BR-AUT-16 | Rejected with "Authentication is temporarily unavailable" when the binding is not stored [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) | validation | — |  |
| BR-AUT-17 | Delay is the backoff in seconds of 2 raised to the number of failures beyond the free failure allowance, capped at the maximum login backoff seconds. [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) | calculation | — |  |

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
| BR-AUT-09 | `guard:_login_verify:372`, `guard:_login_verify:392` [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) |
| BR-AUT-10 | `current_session_revoke_block` [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) |
| BR-AUT-11 | `retry_rethrow` [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) |
| BR-AUT-12 | `guard:invariant-existing-token` raised as `invariant violated: existing_token must not be None` [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) |
| BR-AUT-13 | `session_id_length`, `session_not_deleted` [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) |
| BR-AUT-14 | `rule.guard:google_start:727` [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) |
| BR-AUT-15 | `rule.guard:google_start:726` [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) |
| BR-AUT-16 | `rule.guard:google_start:763` [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) |
| BR-AUT-17 | `_login_record:backoff_delay` [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) |
