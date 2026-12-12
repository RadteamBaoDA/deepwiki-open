# Business Rules: AuthSession

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-AUT-01 | next must be at least 12 characters. [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) | validation | ui | Inconsistency |
| BR-AUT-02 | Google sign-in is rejected with 'Google sign-in is not configured' when the required Google settings are not in place. [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) | validation | — |  |
| BR-AUT-03 | The request is rejected with 'CSRF token is invalid' when the origin is allowed and the CSRF token validation check is met. [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) | validation | — |  |
| BR-AUT-04 | Sign-in fails with 'Email or password is incorrect' when no matching account exists or the password does not match. [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) | validation | — |  |
| BR-AUT-05 | The message 'Reauthentication required' is shown when the authentication age is missing, negative, or greater than 5 minutes. [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) | validation | — |  |
| BR-AUT-06 | The condition of this rule could not be worded in business terms. [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) | validation | — |  |
| BR-AUT-07 | When the session identifier supplied matches the user's current session, the request is refused with the message "Use logout to end the current session". [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) | validation | — |  |
| BR-AUT-08 | A conflict response with status 409 is retried only while attempts remain, and any other status or the final attempt stops further retries. [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) | validation | — |  |
| BR-AUT-09 | If no existing token is present, the system raises the invariant error "invariant violated: existing_token must not be None". [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) | validation | — |  |
| BR-AUT-10 | Sign-in is rejected with the message "Google account is not linked" when no Google identity is linked to the account. [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) | validation | — |  |
| BR-AUT-11 | The message "Too many authentication attempts" is returned when the remaining attempts value is a positive whole number. [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) | validation | — |  |
| BR-AUT-12 | A session identifier that is not exactly 16 characters long is treated as "Session not found". [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) | validation | — |  |
| BR-AUT-13 | "Session not found" is returned when a session operation affects no rows. [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) | validation | — |  |
| BR-AUT-14 | "Origin is not allowed" is returned when the request origin is not permitted by the configured settings. [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) | validation | — |  |
| BR-AUT-15 | "CSRF token is invalid" is returned when the token is missing, malformed, or does not match the token stored for the authenticated session. [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) | validation | — |  |
| BR-AUT-16 | A user cannot remove their last sign-in method, so the request fails with 'Cannot remove the last sign-in method' when no password is set. [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) | validation | — |  |
| BR-AUT-17 | Sign-in is refused with 'Email or password is incorrect' when the owner is missing, the password does not match, or no active account is found. [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) | validation | — |  |
| BR-AUT-18 | Sign-in is refused with a password-incorrect error when the owner is missing or the supplied password does not verify. [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) | validation | — |  |
| BR-AUT-19 | Invitation enrollment is rejected with "Invitation enrollment requires anonymous bearer proof" when a session cookie is present or no invitation token is supplied. [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) | validation | — |  |
| BR-AUT-20 | The condition of this rule could not be worded in business terms. [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) | validation | — |  |
| BR-AUT-21 | Sign-in is refused with the message "Authentication is temporarily unavailable" while the stored record condition applies. [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) | validation | — |  |
| BR-AUT-22 | A new password is rejected with the message: New password must differ from the current password, when it matches the owner's current password. [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) | validation | — |  |
| BR-AUT-23 | No rule text was supplied for this rule, so no business requirement can be stated. [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) | calculation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-AUT-01 | `next.min_length`, `next.min_length.ready` [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) |
| BR-AUT-02 | `rule.guard:google_start:716` [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) |
| BR-AUT-03 | `rule.guard:google_start:719` [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) |
| BR-AUT-04 | `guard:_login_verify:372` [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) |
| BR-AUT-05 | `guard:_require_recent_reauthentication:429` [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| BR-AUT-06 | `rule.guard:google_start:737` Condition: `auth_session is None` [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) |
| BR-AUT-07 | `current_session_revoke_block` [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) |
| BR-AUT-08 | `retry_rethrow` [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566) |
| BR-AUT-09 | `guard:invariant-existing-token` [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) |
| BR-AUT-10 | `guard:identity-missing` [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) |
| BR-AUT-11 | `_login_precheck:lock` [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) |
| BR-AUT-12 | `session_id_length` [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) |
| BR-AUT-13 | `session_not_deleted` [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) |
| BR-AUT-14 | `authorize_owner_write.origin_denied`, `require_account_write.origin_denied` [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) |
| BR-AUT-15 | `authorize_owner_write.csrf_invalid`, `require_account_write.csrf_invalid` [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217) [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| BR-AUT-16 | `guard:last-sign-in-method` [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) |
| BR-AUT-17 | `guard:_login_verify:392` [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) |
| BR-AUT-18 | `password_incorrect_reauth` [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) |
| BR-AUT-19 | `rule.guard:google_start:727` [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) |
| BR-AUT-20 | `rule.guard:google_start:726` Condition: `settings.multi_workspace_enabled` [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) |
| BR-AUT-21 | `rule.guard:google_start:763` [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) |
| BR-AUT-22 | `password_must_differ` [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) |
| BR-AUT-23 | `_login_record:backoff_delay` [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) |
