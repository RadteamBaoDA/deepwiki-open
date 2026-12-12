# UC-AUT-02: Start Google sign-in

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-02 | Begin a Google sign-in for login or invitation only after the request passes configuration, origin, CSRF, and attempt checks. | Signed-in user | POST /api/v1/auth/google/start | inferred [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession
  participant d2 as Data Owner
  a1->>s1: Start Google sign-in
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks settings
  s1->>d1: updates
  s1->>d2: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: Google sign-in is not configured
  end
  break rejected
  s1-->>a1: CSRF protection is not configured
  end
  break rejected
  s1-->>a1: Too many authentication attempts
  end
  break rejected
  s1-->>a1: Origin is not allowed
  end
  Note over s1: 7 more exceptions: see table
```

[auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)

## Main Flow

1. A signed-in user starts Google sign-in by sending the start request. [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)
2. The system checks that the invitation token is at least 40 and at most 256 characters long and that the purpose matches the required format. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)
3. The system checks the incoming request. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)
4. The system rejects the request when Google sign-in is not configured. [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717)
5. The system rejects the request with "CSRF token is invalid" when the origin is not allowed or the CSRF token does not match. [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722)
6. For an invitation, the system checks that invitation acceptance is enabled and rejects the request when it is not. [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726)
7. The system updates the auth session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
8. The system reads the Account Owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Google sign-in is not configured" when Google sign-in is not configured [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) | Google sign-in is not configured |  | [BR-AUT-08](fn-rules--cap-fc749882) |
| E2 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is not configured [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-46](fn-rules--cap-gen) |
| E3 | Rejected with "Too many authentication attempts" when the count of remaining attempts is a whole number greater than 0 [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts |  | [BR-GEN-37](fn-rules--cap-gen) |
| E4 | Rejected with "Origin is not allowed" when the request origin is not allowed [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) | Origin is not allowed |  | [BR-GEN-26](fn-rules--cap-gen) |
| E5 | Rejected with "Authentication required" when no account is found for the session [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) | Authentication required |  | [BR-GEN-27](fn-rules--cap-gen) |
| E6 | Rejected with "Authentication state changed; retry the request" when an exception in the cause chain of the DBAPI error has a sqlstate attribute equal to "55P03" [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-35](fn-rules--cap-gen) |
| E7 | Rejected with "Reauthentication required" when no successful password check is recorded, or it lies in the future, or it is more than 5 minutes old [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) | Reauthentication required |  | [BR-GEN-30](fn-rules--cap-gen) |
| E8 | Rejected with "Authentication is temporarily unavailable" when the binding is not stored [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) | Authentication is temporarily unavailable |  | [BR-AUT-16](fn-rules--cap-fc749882) |
| E9 | Rejected with "CSRF token is invalid" when the request origin is not allowed or the CSRF token is not valid for the owner session (only when `body.purpose in {"login", "invitation"}`) [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) | CSRF token is invalid |  | [BR-GEN-25](fn-rules--cap-gen) |
| E10 | Rejected with "Invitation acceptance is not enabled" when multi-workspace support is not enabled (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) | Invitation acceptance is not enabled |  | [BR-AUT-15](fn-rules--cap-fc749882) |
| E11 | Rejected with "Invitation enrollment requires anonymous bearer proof" when a session cookie is present or the invitation token is missing (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) | Invitation enrollment requires anonymous bearer proof |  | [BR-AUT-14](fn-rules--cap-fc749882) |


## Postconditions

- The system updates the auth session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

## Business Rules

[BR-AUT-02](fn-rules--cap-fc749882), [BR-AUT-03](fn-rules--cap-fc749882), [BR-AUT-07](fn-rules--cap-fc749882), [BR-AUT-08](fn-rules--cap-fc749882), [BR-AUT-14](fn-rules--cap-fc749882), [BR-AUT-15](fn-rules--cap-fc749882), [BR-AUT-16](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-25](fn-rules--cap-gen), [BR-GEN-26](fn-rules--cap-gen), [BR-GEN-27](fn-rules--cap-gen), [BR-GEN-28](fn-rules--cap-gen), [BR-GEN-30](fn-rules--cap-gen), [BR-GEN-34](fn-rules--cap-gen), [BR-GEN-35](fn-rules--cap-gen), [BR-GEN-37](fn-rules--cap-gen), [BR-GEN-43](fn-rules--cap-gen), [BR-GEN-46](fn-rules--cap-gen), [BR-GEN-48](fn-rules--cap-gen) [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-fc749882) [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| S2 | — [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7) |
| S3 | — [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7) |
| S4 | `google_start` [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) |
| S5 | `google_start` [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) |
| S6 | `google_start` [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) |
| S7 | `_account_session` [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) |
| S8 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| E1 | `google_start` [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) |
| E2 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E3 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E4 | `require_account_write` [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) |
| E5 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| E6 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E7 | `_require_recent_reauthentication` [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| E8 | `google_start` [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) |
| E9 | `google_start` [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) |
| E10 | `google_start` [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) |
| E11 | `google_start` [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) |
| UC-AUT-02 | `google_start` [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
