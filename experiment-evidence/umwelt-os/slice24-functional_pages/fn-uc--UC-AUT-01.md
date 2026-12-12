# UC-AUT-01: Check the current signed-in session

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-01 | The system updates Login Session. | Signed-in user | GET /api/v1/auth/session | inferred [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession
  participant d2 as Data Owner
  a1->>s1: Check the current signed-in session
  s1->>s1: checks token
  s1->>s1: checks row, now
  s1->>d1: updates
  s1->>d2: reads
  s1->>s1: checks existing token
  s1->>d1: updates
  s1-->>a1: result
  break Authentication required
  s1-->>a1: Authentication required
  end
  break CSRF protection is not configured
  s1-->>a1: CSRF protection is not configured
  end
  break Authentication state changed retry the request
  s1-->>a1: Authentication state changed retry the request
  end
  break The request could not be completed
  s1-->>a1: The request could not be completed
  end
  Note over s1: 5 more exceptions: see table
```

[auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)

## Main Flow

1. The signed-in user requests the status of their current session. [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)
2. The system checks that a session token was provided and rejects the request if none was. [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
3. The system checks that the request does not break this rule: Authentication required. [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
4. The system updates the login session record. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
5. The system reads the account owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
6. The system checks that the request does not break this rule: The request could not be completed. [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175)
7. The system updates the login session record with the new anti-forgery token. [auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Authentication required" when the token is empty [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) | Authentication required | — | [BR-AUT-20](fn-rules--cap-fc749882) |
| E2 | Rejected with "Authentication required" when the session is missing or its expiry time is not later than the current time [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) | Authentication required | — | [BR-AUT-25](fn-rules--cap-fc749882) |
| E3 | Rejected with "CSRF protection is not configured" when no signing secret is configured for CSRF protection [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured | — | [BR-GEN-62](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication state changed; retry the request" when the underlying exception chain contains an error whose SQLSTATE indicates PostgreSQL nowait lock contention on the owner lock [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request | — | [BR-GEN-50](fn-rules--cap-gen) |
| E5 | Rejected with "Authentication required" when no owner is found for the session [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required | — | [BR-GEN-66](fn-rules--cap-gen) |
| E6 | Rejected with "Authentication required" when the authentication session is missing, belongs to a different owner, or has expired [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required | — | [BR-GEN-41](fn-rules--cap-gen) |
| E7 | Rejected with "Authentication required" when the owner has no active account [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required | — | [BR-GEN-42](fn-rules--cap-gen) |
| E8 | Rejected with "Authentication required" when the session has been idle for longer than the configured session idle hours, measured from its last seen time or, if none is recorded, its creation time (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`) [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) | Authentication required | — | [BR-AUT-21](fn-rules--cap-fc749882) |
| E9 | Rejected with "The request could not be completed" (HTTP 500) when no existing CSRF token is present (only when `csrf_is_current`) [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175)  | 500: The request could not be completed | — | [BR-AUT-15](fn-rules--cap-fc749882) |

### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | Rejected with "Authentication required" when no active account is found for the session [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) | Authentication required | [BR-AUT-10](fn-rules--cap-fc749882) |


## Postconditions

- The system updates the login session record. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
- The system updates the login session record with the new anti-forgery token. [auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)

## Business Rules

[BR-AUT-10](fn-rules--cap-fc749882), [BR-AUT-14](fn-rules--cap-fc749882), [BR-AUT-15](fn-rules--cap-fc749882), [BR-AUT-20](fn-rules--cap-fc749882), [BR-AUT-21](fn-rules--cap-fc749882), [BR-AUT-25](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-35](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-42](fn-rules--cap-gen), [BR-GEN-49](fn-rules--cap-gen), [BR-GEN-50](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-62](fn-rules--cap-gen), [BR-GEN-64](fn-rules--cap-gen), [BR-GEN-66](fn-rules--cap-gen), [BR-GEN-82](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-85](fn-rules--cap-gen) [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [auth/routes.py:565-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L565-L566)

## Test Scenarios

- [Test Scenarios: Authentication and account lifecycle](fn-tests--cap-fc749882) [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| S2 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| S3 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| S4 | `_account_session` [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) |
| S5 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S6 | `auth_session` [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175) |
| S7 | `auth_session` [auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) |
| E1 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| E2 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| E3 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E4 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E5 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E6 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E7 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E8 | `_account_session` [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| E9 | `auth_session` [auth/routes.py:1174-1175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1174-L1175)  |
| C1 | `_account_session` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| UC-AUT-01 | `auth_session` [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
