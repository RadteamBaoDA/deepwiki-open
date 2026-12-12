# UC-AUT-05: Sign in user with login credentials

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-05 | The system creates Login Session. | Visitor | POST /api/v1/auth/login | inferred [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data AuthSession
  a1->>s1: Sign in user with login credentials
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: creates
  s1-->>a1: result
  break rejected
  s1-->>a1: Origin is not allowed
  end
  break rejected
  s1-->>a1: CSRF token is invalid
  end
  break rejected
  s1-->>a1: CSRF protection is not configured
  end
  break rejected
  s1-->>a1: Too many authentication attempts
  end
  Note over s1: 6 more exceptions: see table
```

[auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)

## Main Flow

1. The visitor submits a login request with identifier and password. [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)
2. The system checks that the identifier is at most 320 characters long and the password is at least 1 character long. [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62)
3. The system checks the login request contents. [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62)
4. The system checks that the request does not break this rule: Origin is not allowed. [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312)
5. The system checks that the request does not break this rule: CSRF token is invalid. [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316)
6. The system verifies cookie, submitted. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
7. The system reads the Account Owner matching the submitted identifier. [auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366)
8. The system creates a Login Session for the authenticated owner. [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)
9. The system calculates the delay applied to login attempts. [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Origin is not allowed" when the origin is not allowed [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312) | Origin is not allowed |  | [BR-AUT-22](fn-rules--cap-fc749882) |
| E2 | Rejected with "CSRF token is invalid" when the CSRF cookie and submitted CSRF token fail validation [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) | CSRF token is invalid |  | [BR-AUT-24](fn-rules--cap-fc749882) |
| E3 | Rejected with "CSRF protection is not configured" when the configured signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-79](fn-rules--cap-gen) |
| E4 | Rejected with "Too many authentication attempts" when more than 5 attempts are recorded for the address, or, for any action other than "login", more than 20 attempts are recorded globally [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts |  | [BR-GEN-89](fn-rules--cap-gen) |
| E5 | Rejected with "Too many authentication attempts" when a positive remaining lock time is reported for the login attempt lock [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) | Too many authentication attempts |  | [BR-AUT-19](fn-rules--cap-fc749882) |
| E6 | Rejected with "Authentication state changed; retry the request" when the database reports lock contention with error state "55P03" during a nowait owner or session lock [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-57](fn-rules--cap-gen) |
| E7 | The request is rejected with the message "Email or password is incorrect" when the identifier is longer than 320 characters, does not contain exactly one @, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)  | 401: Email or password is incorrect |  | [BR-GEN-63](fn-rules--cap-gen), [BR-GEN-77](fn-rules--cap-gen) |
| E8 | Rejected with "Email or password is incorrect" when the email and password combination does not match an account [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) | Email or password is incorrect |  | [BR-AUT-13](fn-rules--cap-fc749882) |
| E9 | Rejected with "Email or password is incorrect" when the owner cannot be found, the password does not match, or the owner has no active account under the current multi-workspace setting [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) | Email or password is incorrect |  | [BR-AUT-29](fn-rules--cap-fc749882) |
| E10 | The request is rejected with the message "Password must contain 12 to 128 characters" when the password length is outside the allowed range. [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370) | Password must contain 12 to 128 characters |  | [BR-GEN-20](fn-rules--cap-gen) |


## Postconditions

- The system creates a Login Session for the authenticated owner. [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

## Business Rules

[BR-AUT-01](fn-rules--cap-fc749882), [BR-AUT-07](fn-rules--cap-fc749882), [BR-AUT-13](fn-rules--cap-fc749882), [BR-AUT-19](fn-rules--cap-fc749882), [BR-AUT-22](fn-rules--cap-fc749882), [BR-AUT-24](fn-rules--cap-fc749882), [BR-AUT-29](fn-rules--cap-fc749882), [BR-AUT-36](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-107](fn-rules--cap-gen), [BR-GEN-108](fn-rules--cap-gen), [BR-GEN-110](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-57](fn-rules--cap-gen), [BR-GEN-63](fn-rules--cap-gen), [BR-GEN-73](fn-rules--cap-gen), [BR-GEN-77](fn-rules--cap-gen), [BR-GEN-79](fn-rules--cap-gen), [BR-GEN-81](fn-rules--cap-gen), [BR-GEN-89](fn-rules--cap-gen) [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62)

## Test Scenarios

- [Test Scenarios: Account and Session Management](fn-tests--cap-fc749882) [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)

## Traceability

| Item | Code |
|---|---|
| S1 | `login` [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| S2 | — [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) |
| S3 | — [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) |
| S4 | `login` [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312) |
| S5 | `login` [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) |
| S6 | `_valid_csrf` [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) |
| S7 | `_login_verify` [auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S8 | `_login_verify` [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) |
| S9 | `_login_record` [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) |
| E1 | `login` [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312) |
| E2 | `login` [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) |
| E3 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E4 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E5 | `_login_precheck` [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) |
| E6 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E7 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)  [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) |
| E8 | `_login_verify` [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) |
| E9 | `_login_verify` [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) |
| E10 | `recover_bootstrap_account_in_uow` [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370) |
| UC-AUT-05 | `login` [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
