# UC-AUT-03: Check Google sign-in status

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-03 | Confirm that the user's session is valid before reporting their Google sign-in status. | Signed-in user | GET /api/v1/auth/google/status | inferred [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession
  participant d2 as Data Owner
  a1->>s1: Check Google sign-in status
  s1->>s1: checks token
  s1->>s1: checks row, now
  s1->>s1: checks now, seen, idle hours
  s1->>d1: updates
  s1->>d2: reads
  s1-->>a1: result
  break Authentication required
  s1-->>a1: Authentication required
  end
  Note over s1: 2 more exceptions: see table
```

[auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)

## Main Flow

1. A signed-in user requests their Google sign-in status. [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)
2. The system checks that the request does not break this rule: BR-AUT-20: Rejected with "Authentication required" when no token is presented. [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
3. The system checks that the request does not break this rule: BR-AUT-25: Rejected with "Authentication required" when the auth session is not found or `row.expires_at <= now`. [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
4. The system checks that the request does not break this rule: BR-AUT-21: Rejected with "Authentication required" when the time since the session was last seen is longer than the configured idle hours (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`). [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
5. The system updates the login session's last-seen time. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
6. The system reads the account owner record for the session. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Authentication required" when no token is presented [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) | Authentication required | — | [BR-AUT-20](fn-rules--cap-fc749882) |
| E2 | Rejected with "Authentication required" when the auth session is not found or `row.expires_at <= now` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) | Authentication required | — | [BR-AUT-25](fn-rules--cap-fc749882) |
| E3 | Rejected with "Authentication required" when the time since the session was last seen is longer than the configured idle hours (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`) [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) | Authentication required | — | [BR-AUT-21](fn-rules--cap-fc749882) |

### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | Rejected with "Authentication required" when no account is found for the session owner [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) | Authentication required | [BR-AUT-10](fn-rules--cap-fc749882) |


## Postconditions

- The system updates the login session's last-seen time. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

## Business Rules

[BR-AUT-10](fn-rules--cap-fc749882), [BR-AUT-20](fn-rules--cap-fc749882), [BR-AUT-21](fn-rules--cap-fc749882), [BR-AUT-25](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-35](fn-rules--cap-gen), [BR-GEN-64](fn-rules--cap-gen) [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-fc749882) [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| S2 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| S3 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| S4 | `_account_session` [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| S5 | `_account_session` [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) |
| S6 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| E1 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| E2 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| E3 | `_account_session` [auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) |
| C1 | `_account_session` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| UC-AUT-03 | `google_status` [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
