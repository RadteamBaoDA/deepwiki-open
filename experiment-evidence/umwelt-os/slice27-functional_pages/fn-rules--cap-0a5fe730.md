# Business Rules: Account authentication and session management

## Rules

| Class | Rules |
|---|---|
| validation | 18 |
| state | 1 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-GOO-01 | Userinfo email verified must pass its custom check [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) | validation | api |  |
| BR-GOO-02 | State must be at most 256 characters long [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005) | validation | api |  |
| BR-GOO-03 | Userinfo sub must be at most 255 characters long [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) | validation | api |  |
| BR-GOO-04 | Rejected when await get active account(session, owner.id, multi_workspace_enabled=settings.multi_workspace_enabled) is None, where session and settings.multi_workspace_enabled come from the request [auth/routes.py:1101-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1101-L1109) | validation | — |  |
| BR-GOO-05 | Rejected when the identity for the Google subject is missing or belongs to a different owner than the owner being signed in [auth/routes.py:918-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L918-L920) | validation | — |  |
| BR-GOO-06 | Rejected with "Google account is not linked" when no Google identity is linked to the owner's account [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) | validation | — |  |
| BR-GOO-07 | Rejected when the owner id is not a whole number or is a true/false value [auth/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L943-L944) | validation | — |  |
| BR-GOO-08 | Rejected when the Google identity is already linked to a user other than the owner [auth/routes.py:951-953](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L951-L953) | validation | — |  |
| BR-GOO-09 | Rejected when `normalize_account_email(userinfo['email']) raises ValueError` [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) | validation | — |  |
| BR-GOO-10 | Rejected when the identity data returned by Google fails validation [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) | validation | — |  |
| BR-GOO-11 | Rejected with "Cannot remove the last sign-in method" when the owner's password hash is empty [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) | validation | — |  |
| BR-GOO-12 | Rejected when the owner is None, or the active-account check for the owner, run with multi_workspace_enabled set to settings.multi_workspace_enabled, returns None [auth/routes.py:906-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L906-L916) | validation | — |  |
| BR-GOO-13 | Rejected when the owner account is missing [auth/routes.py:955-957](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L955-L957) | validation | — |  |
| BR-GOO-14 | Rejected when the enrollment proof is not stored [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871) | validation | — |  |
| BR-GOO-15 | Rejected when the Google subject is already linked to a different owner, or the owner's linked Google identity has a different issuer or subject [auth/routes.py:975-979](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L975-L979) | validation | — |  |
| BR-GOO-16 | Rejected when the invitation target's email differs from the Google account email [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853) | validation | — |  |
| BR-GOO-17 | Rejected when the Google sign-in transaction is malformed, its purpose is not login, link or invitation, its binding is missing or does not match the binding cookie, or Google sign-in is not configured [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) | validation | — |  |
| BR-GOO-18 | Rejected when the session recorded in the sign-in transaction differs from the current login session, or the owner's account is no longer active [auth/routes.py:961-971](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L961-L971) | validation | — |  |
| BR-GOO-19 | Rejected with "Authentication is temporarily unavailable" when `asyncio.timeout(2) raises RedisError or TimeoutError` [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) | state | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-GOO-01 | `userinfo.email_verified (custom)` [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) |
| BR-GOO-02 | `state (max_length)` [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005) |
| BR-GOO-03 | `userinfo.sub (max_length)` [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) |
| BR-GOO-04 | `guard:owner-inactive-after-lock` [auth/routes.py:1101-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1101-L1109) |
| BR-GOO-05 | `rule.guard:_google_login_branch:918` [auth/routes.py:918-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L918-L920) |
| BR-GOO-06 | `guard:identity-missing` [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) |
| BR-GOO-07 | `rule.guard:_google_link_branch:943` [auth/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L943-L944) |
| BR-GOO-08 | `rule.guard:_google_link_branch:951` [auth/routes.py:951-953](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L951-L953) |
| BR-GOO-09 | `guard:email-normalization-failed` [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) |
| BR-GOO-10 | `guard:userinfo-invalid` [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) |
| BR-GOO-11 | `guard:last-sign-in-method` [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) |
| BR-GOO-12 | `rule.guard:_google_login_branch:906` [auth/routes.py:906-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L906-L916) |
| BR-GOO-13 | `rule.guard:_google_link_branch:955` [auth/routes.py:955-957](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L955-L957) |
| BR-GOO-14 | `rule.guard:_google_invitation_branch:870` [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871) |
| BR-GOO-15 | `guard:identity-owner-or-issuer-mismatch` [auth/routes.py:975-979](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L975-L979) |
| BR-GOO-16 | `rule.guard:_google_invitation_branch:851` [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853) |
| BR-GOO-17 | `guard:binding-or-transaction-invalid` [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) |
| BR-GOO-18 | `guard:session-hash-or-active-account` [auth/routes.py:961-971](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L961-L971) |
| BR-GOO-19 | `guard:redis-unavailable` [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) |
