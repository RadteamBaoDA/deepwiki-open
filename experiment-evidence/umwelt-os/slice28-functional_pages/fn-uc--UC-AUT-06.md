# UC-AUT-06: Reauthenticate account owner with password

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-06 | Confirm the signed-in owner's identity with their password so that sensitive actions can proceed. | User with account write access | POST /api/v1/auth/reauthenticate | inferred [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data AuthSession
  a1->>s1: Reauthenticate account owner with password
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks per address, global count, action
  s1->>d1: reads
  s1->>d2: updates
  s1-->>a1: result
  break Too many authentication attempts
  s1-->>a1: Too many authentication attempts
  end
  break Authentication state changed retry the request
  s1-->>a1: Authentication state changed retry the request
  end
  break Authentication required
  s1-->>a1: Authentication required
  end
  break CSRF token is invalid
  s1-->>a1: CSRF token is invalid
  end
  Note over s1: 4 more exceptions: see table
```

[auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631)

## Preconditions

- Requires account write. [auth/routes.py:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L634-L634)

## Main Flow

1. A user with account write access submits a password reauthentication request. [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631)
2. The submitted password must be at least 1 character long and at most 128 characters long. [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27)
3. The system checks that the request is well formed. [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27)
4. The system checks the attempt limits for the client address and overall, and rejects the request when one address exceeds 5 attempts or a non-login action exceeds 20 overall attempts. [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
5. The system checks that the request does not break this rule: BR-GEN-66: Rejected with "Authentication required" when the owner record is not found. [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520)
6. The system reads the Account Owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system checks that the request does not break this rule: BR-AUT-23: Rejected with "Password is incorrect" when the owner is missing, or the body password does not verify against the owner password hash using verify password. [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645)
8. The system updates the Login Session to record the reauthentication. [auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Too many authentication attempts" when more than 5 authentication attempts come from the same address, or, for any action other than login, more than 20 authentication attempts are made overall [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts | — | [BR-GEN-72](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication state changed; retry the request" when a PostgreSQL lock-not-available error with SQLSTATE 55P03 is found in the error chain [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request | — | [BR-GEN-50](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication required" when the owner record is not found [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required | — | [BR-GEN-66](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication required" when the stored session for the requested owner is missing, belongs to a different owner, or has expired [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required | — | [BR-GEN-41](fn-rules--cap-gen) |
| E5 | Rejected with "Authentication required" when get active account returns no active account for the owner id under the multi-workspace enabled setting in the request app state settings [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required | — | [BR-GEN-42](fn-rules--cap-gen) |
| E6 | Rejected with "CSRF token is invalid" [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid | — | [BR-GEN-45](fn-rules--cap-gen) |
| E7 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is not configured [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured | — | [BR-GEN-62](fn-rules--cap-gen) |
| E8 | Rejected with "Password is incorrect" when the owner is missing, or the body password does not verify against the owner password hash using verify password [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) | Password is incorrect | — | [BR-AUT-23](fn-rules--cap-fc749882) |


## Postconditions

- The system updates the Login Session to record the reauthentication. [auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646)

## Business Rules

[BR-AUT-04](fn-rules--cap-fc749882), [BR-AUT-06](fn-rules--cap-fc749882), [BR-AUT-23](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-35](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-42](fn-rules--cap-gen), [BR-GEN-45](fn-rules--cap-gen), [BR-GEN-49](fn-rules--cap-gen), [BR-GEN-50](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-62](fn-rules--cap-gen), [BR-GEN-64](fn-rules--cap-gen), [BR-GEN-66](fn-rules--cap-gen), [BR-GEN-72](fn-rules--cap-gen), [BR-GEN-82](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-85](fn-rules--cap-gen) [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-fc749882) [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631)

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
| S8 | `reauthenticate` [auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) |
| E1 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E2 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E3 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E4 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E5 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E6 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E7 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E8 | `reauthenticate` [auth/routes.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L642-L645) |
| UC-AUT-06 | `reauthenticate` [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
