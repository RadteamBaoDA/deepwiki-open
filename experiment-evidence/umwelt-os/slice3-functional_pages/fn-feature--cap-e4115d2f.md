# Authentication and account access management

## What It Is For

The authentication and account access feature lets people sign in securely, either with a password or with a Google account. [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) Sign-in attempts are checked before they are accepted, and requests are rejected when they are malformed, use a disallowed purpose, lack a matching binding, or arrive when Google sign-in is not configured. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) Google account details that fail validation are also rejected, which keeps unreliable identity data out of user records. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) Account email addresses are normalized before use, and any address that cannot be normalized is refused as invalid. [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) The sign-in state value may be at most 256 characters, and the subject identifier may be at most 255 characters. [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) A request is rejected when the target account's email does not match the email supplied, and this check applies only where the relevant record is already stored. [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853) [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871) They can also view the login sessions linked to their account, which supports oversight of account access. [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) External clients can check whether Google sign-in is available before offering it to users. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) An external client can obtain a security token only when protection against cross-site request forgery is properly configured. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) If the temporary store holding sign-in state fails or times out, the user sees the message "Authentication is temporarily unavailable" instead of an unclear error. [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) Retention, export, and deletion rules are grouped with sign-in and access management, and signed-in users can preview, accept, and track an account deletion request. The source material does not state a repository-level purpose, so this summary describes only the account access capabilities that are documented. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Who Uses It

- External client
- User

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-AUTH-01 | [Issue CSRF token](fn-uc--UC-AUTH-01) | command | External client [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | [Handle Google sign-in callback](fn-uc--UC-AUTH-02) | command | External client [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-AUTH-03 | [List user sessions](fn-uc--UC-AUTH-03) | command | External client [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

## Rules

The business rules of this feature are listed in [Business Rules: Authentication and account access management](fn-rules--cap-e4115d2f) [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005).

## Traceability

| Use case | Code |
|---|---|
| UC-AUTH-01 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-AUTH-03 | `list_sessions` [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
