# UC-AUT-05: Log out of the current sign-in session

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-05 | The system deletes Sign-in Session. | User with account write access | POST /api/v1/auth/logout | inferred [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data AuthSession
  a1->>s1: Log out of the current sign-in session
  s1->>s1: checks
  s1->>s1: checks
  s1->>d1: reads
  s1->>s1: checks csrf token, auth session
  s1->>d2: deletes
  s1-->>a1: result
  break rejected
  s1-->>a1: Authentication state changed retry the request
  end
  break rejected
  s1-->>a1: Authentication required
  end
  break rejected
  s1-->>a1: CSRF token is invalid
  end
  break rejected
  s1-->>a1: CSRF protection is not configured
  end
  Note over s1: 2 more exceptions: see table
```

[auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)

## Preconditions

- Requires account write. [auth/routes.py:1191-1191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1191-L1191)

## Main Flow

1. A user with account write access sends a logout request. [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)
2. The system checks that an Account Owner is found for the request and rejects it with "Authentication required" if none is found. [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520)
3. The system checks that the request does not break this rule: Authentication required. [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532)
4. The system reads the Account Owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system checks the CSRF token against the CSRF cookie and the stored session value and rejects the request with "CSRF token is invalid" if the check fails. [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
6. The system deletes the Sign-in Session. [auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Authentication state changed; retry the request" [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-42](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication required" when no owner is found for the stale session [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required |  | [BR-GEN-58](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication required" when no auth session is found for the owner, the session belongs to a different owner, or the session has expired [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required |  | [BR-GEN-33](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication required" when no active account is found for the owner [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required |  | [BR-GEN-34](fn-rules--cap-gen) |
| E5 | Rejected with "CSRF token is invalid" when the CSRF check is enabled and the CSRF cookie is invalid or the stored CSRF hash does not match the supplied CSRF token [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid |  | [BR-GEN-37](fn-rules--cap-gen) |
| E6 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is not configured [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-54](fn-rules--cap-gen) |


## Postconditions

- The system deletes the Sign-in Session. [auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)

## Business Rules

[BR-GEN-01](fn-rules--cap-gen), [BR-GEN-27](fn-rules--cap-gen), [BR-GEN-33](fn-rules--cap-gen), [BR-GEN-34](fn-rules--cap-gen), [BR-GEN-37](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-42](fn-rules--cap-gen), [BR-GEN-48](fn-rules--cap-gen), [BR-GEN-54](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-58](fn-rules--cap-gen) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

## Test Scenarios

- [Test Scenarios: Account and session access](fn-tests--cap-fc749882) [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| S2 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| S3 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S5 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| S6 | `logout` [auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) |
| E1 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E2 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E3 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E4 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E5 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E6 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| UC-AUT-05 | `logout` [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
