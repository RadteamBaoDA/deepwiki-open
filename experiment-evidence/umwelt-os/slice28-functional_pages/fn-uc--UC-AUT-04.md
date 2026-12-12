# UC-AUT-04: POST /api/v1/auth/login Login Session

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-04 | Let the user sign in with email and password and start a Login Session only after origin, CSRF, attempt-limit, and credential checks pass. | Visitor | POST /api/v1/auth/login | inferred [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data AuthSession
  a1->>s1: POST /api/v1/auth/login Login Session
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: creates
  s1-->>a1: result
  break Origin is not allowed
  s1-->>a1: Origin is not allowed
  end
  break CSRF token is invalid
  s1-->>a1: CSRF token is invalid
  end
  break CSRF protection is not configured
  s1-->>a1: CSRF protection is not configured
  end
  break Too many authentication attempts
  s1-->>a1: Too many authentication attempts
  end
  Note over s1: 5 more exceptions: see table
```

[auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)

## Main Flow

1. Visitor submits a login request with an email identifier and password. [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)
2. The system checks that the identifier is at most 320 characters long and the password is at least 1 characters long. [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62)
3. The system checks that the login request is well formed. [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62)
4. The system checks that the request does not break this rule: BR-GEN-33: Rejected with "Origin is not allowed" when the request origin is not allowed. [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312)
5. The system checks that the request does not break this rule: BR-GEN-34: Rejected with "CSRF token is invalid" when the CSRF token does not validate against the request cookie. [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316)
6. The system checks cookie and submitted. [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
7. The system reads the Account Owner matching the normalized email. [auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366)
8. The system creates a Login Session for the signed-in Account Owner. [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Origin is not allowed" when the request origin is not allowed [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312) | Origin is not allowed | — | [BR-GEN-33](fn-rules--cap-gen) |
| E2 | Rejected with "CSRF token is invalid" when the CSRF token does not validate against the request cookie [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) | CSRF token is invalid | — | [BR-GEN-34](fn-rules--cap-gen) |
| E3 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is not configured [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured | — | [BR-GEN-62](fn-rules--cap-gen) |
| E4 | Rejected with "Too many authentication attempts" when more than 5 authentication attempts come from the same address, or, for any action other than login, more than 20 authentication attempts are made overall [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts | — | [BR-GEN-72](fn-rules--cap-gen) |
| E5 | Rejected with "Too many authentication attempts" when the remaining lock time in seconds reported by the cache is a positive integer [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) | Too many authentication attempts | — | [BR-AUT-16](fn-rules--cap-fc749882) |
| E6 | Rejected with "Sign-in is temporarily busy; retry shortly" (HTTP 503) when a PostgreSQL lock-not-available error with SQLSTATE 55P03 is found in the error chain [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439)  | 503: Sign-in is temporarily busy; retry shortly | — | — |
| E7 | If the identifier is longer than 320 characters, contains whitespace, or does not contain exactly one @ sign, the login is rejected with "Email or password is incorrect". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)  | 401: Email or password is incorrect; the system then recalculates delay | — | [BR-GEN-55](fn-rules--cap-gen), [BR-GEN-60](fn-rules--cap-gen) |
| E8 | Rejected with "Email or password is incorrect" when no account matches the email or the password does not match [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) | Email or password is incorrect | — | [BR-AUT-11](fn-rules--cap-fc749882) |
| E9 | Rejected with "Email or password is incorrect" when the owner is missing, the entered password does not match, or the owner account is not active [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) | Email or password is incorrect | — | [BR-AUT-22](fn-rules--cap-fc749882) |


## Postconditions

- The system creates a Login Session for the signed-in Account Owner. [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

## Business Rules

[BR-AUT-01](fn-rules--cap-fc749882), [BR-AUT-05](fn-rules--cap-fc749882), [BR-AUT-11](fn-rules--cap-fc749882), [BR-AUT-16](fn-rules--cap-fc749882), [BR-AUT-22](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-33](fn-rules--cap-gen), [BR-GEN-34](fn-rules--cap-gen), [BR-GEN-35](fn-rules--cap-gen), [BR-GEN-49](fn-rules--cap-gen), [BR-GEN-55](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-60](fn-rules--cap-gen), [BR-GEN-62](fn-rules--cap-gen), [BR-GEN-64](fn-rules--cap-gen), [BR-GEN-72](fn-rules--cap-gen), [BR-GEN-82](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-85](fn-rules--cap-gen) [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-fc749882) [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)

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
| E1 | `login` [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312) |
| E2 | `login` [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) |
| E3 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E4 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E5 | `_login_precheck` [auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) |
| E6 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439)  |
| E7 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)  [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) |
| E8 | `_login_verify` [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) |
| E9 | `_login_verify` [auth/routes.py:392-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L392-L402) |
| UC-AUT-04 | `login` [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
