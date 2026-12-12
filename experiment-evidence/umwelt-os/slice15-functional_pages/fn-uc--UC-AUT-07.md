# UC-AUT-07: Reauthenticate account with password

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-07 | The system checks that the request does not break this rule: _PASSWORD_INCORRECT. | User with account write access | POST /api/v1/auth/reauthenticate | inferred [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data Owner
  a1->>s1: Reauthenticate account with password
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks per address, global count, action
  s1->>d1: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: Too many authentication attempts
  end
  break rejected
  s1-->>a1: Authentication state changed retry the…
  end
  break rejected
  s1-->>a1: Authentication required
  end
  break rejected
  s1-->>a1: CSRF token is invalid
  end
  Note over s1: 5 more exceptions: see table
```

[auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631)

## Preconditions

- Requires account write. [auth/routes.py:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L634-L634)

## Main Flow

1. A user with account write access submits their password to the reauthentication request. [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631)
2. The submitted password must be at most 128 characters long and at least 1 characters long. [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27)
3. The system checks the contents of the request. [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27)
4. The system checks recent authentication attempts from the address and across all users, and rejects the request when too many attempts have been made. [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
5. The system checks that an account owner is authenticated and rejects the request when none is found. [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520)
6. The system reads the Account Owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system checks that the request does not break this rule: _PASSWORD_INCORRECT. [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Too many authentication attempts" when more than 5 attempts are recorded for the address, or, for any action other than "login", more than 20 attempts are recorded globally [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts |  | [BR-GEN-89](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication state changed; retry the request" when the database reports lock contention with error state "55P03" during a nowait owner or session lock [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-57](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication required" when the owner cannot be found for the stale session [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required |  | [BR-GEN-83](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication required" when the authentication session is missing, is not owned by the owner, or has expired [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required |  | [BR-GEN-47](fn-rules--cap-gen) |
| E5 | Rejected with "Authentication required" when the owner has no active account under the current workspace setting [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required |  | [BR-GEN-48](fn-rules--cap-gen) |
| E6 | Rejected with "CSRF token is invalid" when CSRF checking is required and the CSRF cookie fails validation or the CSRF token does not match the session's stored CSRF hash [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid |  | [BR-GEN-51](fn-rules--cap-gen) |
| E7 | Rejected with "CSRF protection is not configured" when the configured signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-79](fn-rules--cap-gen) |
| E8 | Rejected with "_PASSWORD_INCORRECT" when the owner cannot be found or the supplied password does not match the owner's stored password [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) | _PASSWORD_INCORRECT |  | [BR-AUT-30](fn-rules--cap-fc749882) |
| E9 | A password that is not 12 to 128 characters long is rejected with the message "Password must contain 12 to 128 characters". [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370) | Password must contain 12 to 128 characters |  | [BR-GEN-20](fn-rules--cap-gen) |


## Business Rules

[BR-AUT-06](fn-rules--cap-fc749882), [BR-AUT-08](fn-rules--cap-fc749882), [BR-AUT-30](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-107](fn-rules--cap-gen), [BR-GEN-108](fn-rules--cap-gen), [BR-GEN-110](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-47](fn-rules--cap-gen), [BR-GEN-48](fn-rules--cap-gen), [BR-GEN-51](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-57](fn-rules--cap-gen), [BR-GEN-73](fn-rules--cap-gen), [BR-GEN-79](fn-rules--cap-gen), [BR-GEN-81](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-89](fn-rules--cap-gen) [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645)

## Test Scenarios

- [Test Scenarios: Account and Session Management](fn-tests--cap-fc749882) [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| S2 | — [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) |
| S3 | — [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) |
| S4 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| S5 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| S6 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S7 | `reauthenticate` [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) |
| E1 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E2 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E3 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E4 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E5 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E6 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E7 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E8 | `reauthenticate` [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) |
| E9 | `recover_bootstrap_account_in_uow` [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370) |
| UC-AUT-07 | `reauthenticate` [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
