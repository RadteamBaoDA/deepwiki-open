# UC-AUT-02: POST /api/v1/auth/google/start Sign-in Session

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-02 | The system updates Sign-in Session. | Signed-in user | POST /api/v1/auth/google/start | inferred [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession
  participant d2 as Data Owner
  a1->>s1: POST /api/v1/auth/google/start Sign-in…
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
  Note over s1: 18 more exceptions: see table
```

[auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)

## Main Flow

1. The signed-in user submits a request to start Google sign-in. [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)
2. The system checks that the invitation token is at least 40 and at most 256 characters long and that the purpose matches the required format. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)
3. The system checks the request contents. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)
4. The system checks that the request does not break this rule: Google sign-in is not configured. [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717)
5. The system checks that the request does not break this rule: CSRF token is invalid. [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722)
6. The system checks that the request does not break this rule: Invitation acceptance is not enabled. [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726)
7. The system updates the signed-in user's sign-in session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
8. The system reads the account owner record. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Google sign-in is not configured" when "Google sign-in is not configured" [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) | Google sign-in is not configured |  | [BR-AUT-10](fn-rules--cap-fc749882) |
| E2 | Rejected with "CSRF protection is not configured" when the configured CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-79](fn-rules--cap-gen) |
| E3 | Rejected with "Too many authentication attempts" when more than 5 attempts come from the same address, or a non-login action has more than 20 attempts globally [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts |  | [BR-GEN-89](fn-rules--cap-gen) |
| E4 | Rejected with "Origin is not allowed" when the request origin is not allowed [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) | Origin is not allowed |  | [BR-AUT-22](fn-rules--cap-fc749882) |
| E5 | Rejected with "Authentication required" when no authentication token is supplied [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) | Authentication required |  | [BR-AUT-27](fn-rules--cap-fc749882) |
| E6 | Rejected with "Authentication required" when no matching session is found, or the session's expiry time is at or before the current time [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) | Authentication required |  | [BR-AUT-32](fn-rules--cap-fc749882) |
| E7 | Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, contains whitespace, or does not contain exactly one "@" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) | Invalid email identifier |  | [BR-GEN-63](fn-rules--cap-gen) |
| E8 | Rejected with "Invalid email identifier" when the email identifier has an empty local part or domain, or its local part exceeds 64 characters [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) | Invalid email identifier |  | [BR-GEN-77](fn-rules--cap-gen) |
| E9 | Rejected with "Authentication required" when no active account is found [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) | Authentication required |  | [BR-AUT-12](fn-rules--cap-fc749882) |
| E10 | Rejected with "CSRF token is invalid" when the CSRF cookie and submitted token do not validate, or the submitted token does not match the signed proof bound to the session [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) | CSRF token is invalid |  | [BR-AUT-23](fn-rules--cap-fc749882) |
| E11 | Rejected with "Authentication required" when no authentication session is found for the caller [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) | Authentication required |  | [BR-AUT-14](fn-rules--cap-fc749882) |
| E12 | Rejected with "Authentication state changed; retry the request" when the database reports the lock-not-available error state 55P03 while the owner lock is being acquired [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-57](fn-rules--cap-gen) |
| E13 | Rejected with "Authentication required" when the owner of the stale session is missing [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required |  | [BR-GEN-83](fn-rules--cap-gen) |
| E14 | Rejected with "Authentication required" when the session is missing, belongs to a different owner than the requested owner, or its expiry time has passed [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required |  | [BR-GEN-47](fn-rules--cap-gen) |
| E15 | Rejected with "Authentication required" when the account lookup finds no active account for the owner [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required |  | [BR-GEN-48](fn-rules--cap-gen) |
| E16 | Rejected with "CSRF token is invalid" when CSRF checking is enabled and the CSRF cookie check fails or the supplied CSRF token does not match the session's CSRF value [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid |  | [BR-GEN-51](fn-rules--cap-gen) |
| E17 | Rejected with "Reauthentication required" when the reauthentication timestamp is missing, lies in the future, or is more than five minutes old [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) | Reauthentication required |  | [BR-GEN-45](fn-rules--cap-gen) |
| E18 | Rejected with "Authentication is temporarily unavailable" when the binding is not stored [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) | Authentication is temporarily unavailable |  | [BR-AUT-34](fn-rules--cap-fc749882) |
| E19 | Rejected with "CSRF token is invalid" when the origin is not allowed or the CSRF token is invalid (only when `body.purpose in {"login", "invitation"}`) [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) | CSRF token is invalid |  | [BR-AUT-11](fn-rules--cap-fc749882) |
| E20 | Rejected with "Invitation acceptance is not enabled" when multi-workspace support is not enabled (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) | Invitation acceptance is not enabled |  | [BR-AUT-33](fn-rules--cap-fc749882) |
| E21 | Rejected with "Invitation enrollment requires anonymous bearer proof" when the request carries a session cookie or no invitation token is provided (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) | Invitation enrollment requires anonymous bearer proof |  | [BR-AUT-31](fn-rules--cap-fc749882) |
| E22 | Rejected with "Authentication required" when the session has been idle for longer than the configured idle limit in hours (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`) [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) | Authentication required |  | [BR-AUT-28](fn-rules--cap-fc749882) |


## Postconditions

- The system updates the signed-in user's sign-in session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

## Business Rules

[BR-AUT-02](fn-rules--cap-fc749882), [BR-AUT-03](fn-rules--cap-fc749882), [BR-AUT-09](fn-rules--cap-fc749882), [BR-AUT-10](fn-rules--cap-fc749882), [BR-AUT-11](fn-rules--cap-fc749882), [BR-AUT-12](fn-rules--cap-fc749882), [BR-AUT-14](fn-rules--cap-fc749882), [BR-AUT-22](fn-rules--cap-fc749882), [BR-AUT-23](fn-rules--cap-fc749882), [BR-AUT-27](fn-rules--cap-fc749882), [BR-AUT-28](fn-rules--cap-fc749882), [BR-AUT-31](fn-rules--cap-fc749882), [BR-AUT-32](fn-rules--cap-fc749882), [BR-AUT-33](fn-rules--cap-fc749882), [BR-AUT-34](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-45](fn-rules--cap-gen), [BR-GEN-47](fn-rules--cap-gen), [BR-GEN-48](fn-rules--cap-gen), [BR-GEN-51](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-57](fn-rules--cap-gen), [BR-GEN-63](fn-rules--cap-gen), [BR-GEN-73](fn-rules--cap-gen), [BR-GEN-77](fn-rules--cap-gen), [BR-GEN-79](fn-rules--cap-gen), [BR-GEN-81](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-89](fn-rules--cap-gen) [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)

## Test Scenarios

- [Test Scenarios: Identity, session and account security management](fn-tests--cap-fc749882) [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)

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
| E6 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| E7 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E8 | `normalize_account_email` [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) |
| E9 | `_account_session` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| E10 | `require_account_write` [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| E11 | `google_start` [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) |
| E12 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E13 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E14 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E15 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E16 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E17 | `_require_recent_reauthentication` [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| E18 | `google_start` [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) |
| E19 | `google_start` [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) |
| E20 | `google_start` [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) |
| E21 | `google_start` [auth/routes.py:727-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L727-L730) |
| E22 | `_account_session` [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| UC-AUT-02 | `google_start` [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
