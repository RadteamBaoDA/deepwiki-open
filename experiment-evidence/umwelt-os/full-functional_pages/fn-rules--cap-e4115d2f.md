# Business Rules: Authentication and session management

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-AUTH-01 | Email verified must pass its custom check [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) | validation | api |  |
| BR-AUTH-02 | State must be at most 256 characters long [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005) | validation | api |  |
| BR-AUTH-03 | Sub must be at most 255 characters long [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) | validation | api |  |
| BR-AUTH-04 | An account email that fails normalization with a value error is rejected. [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) | validation | — |  |
| BR-AUTH-05 | Sign-in is rejected when the Google user information fails validation. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) | validation | — |  |
| BR-AUTH-06 | Authentication is refused when the stored credential applies. [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871) | validation | — |  |
| BR-AUTH-07 | Access is rejected when the target account's email does not match the email supplied in the request. [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853) | validation | — |  |
| BR-AUTH-08 | A sign-in transaction is refused when it is not a valid transaction, its purpose is not permitted, its binding is missing or does not match, or Google sign-in has not been configured. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) | validation | — |  |
| BR-AUTH-09 | When a cache connection error or timeout occurs while retrieving the OAuth state, the system rejects authentication with the message 'Authentication is temporarily unavailable.' [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) | state | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-AUTH-01 | `userinfo.email_verified (custom)` [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) |
| BR-AUTH-02 | `state (max_length)` [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005) |
| BR-AUTH-03 | `userinfo.sub (max_length)` [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) |
| BR-AUTH-04 | `guard:email-normalization-failed` [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) |
| BR-AUTH-05 | `guard:userinfo-invalid` [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) |
| BR-AUTH-06 | `rule.guard:_google_invitation_branch:870` [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871) |
| BR-AUTH-07 | `rule.guard:_google_invitation_branch:851` [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853) |
| BR-AUTH-08 | `guard:binding-or-transaction-invalid` [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) |
| BR-AUTH-09 | `guard:redis-unavailable` [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) |
