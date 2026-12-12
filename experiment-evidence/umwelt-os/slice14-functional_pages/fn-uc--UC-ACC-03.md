# UC-ACC-03: GET /api/v1/auth/google/callback Google Sign-In Link

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ACC-03 | Finish a Google sign-in, link, or invitation so the user can be signed in with a validated Google account. | Signed-in user | GET /api/v1/auth/google/callback | inferred [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |

- Side effects (conditional): Google Sign-In Link, SESSION_COOKIE [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data GoogleIdentity
  participant d3 as Data SESSION_COOKIE
  a1->>s1: GET /api/v1/auth/google/callback Google…
  s1->>s1: validates the request
  s1->>s1: checks transaction, purpose, binding, s…
  s1->>s1: checks userinfo
  s1->>d1: reads
  s1->>d2: writes
  opt may delete SESSION_COOKIE
  s1->>d3: deletes
  end
  s1-->>a1: result
  break rejected
  s1-->>a1: Authentication is temporarily unavailab…
  end
  break rejected
  s1-->>a1: Invalid email identifier
  end
  break rejected
  s1-->>a1: Authentication state changed retry the…
  end
  break rejected
  s1-->>a1: Authentication required
  end
  Note over s1: 3 more exceptions: see table
```

[auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Main Flow

1. The signed-in user returns from Google to the sign-in callback. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
2. The system checks that the Google email is verified and that the Google subject identifier is at most 255 characters long. [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025)
3. The system rejects the callback if the saved sign-in transaction is missing or malformed, its purpose is not login, link, or invitation, its binding does not match the browser binding, or Google sign-in is not configured. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
4. The system rejects the callback if the Google user information is not valid. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
5. The system verifies userinfo. [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)
6. The system reads the current login session and the user account. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483)
7. The system creates or updates the Google sign-in link for the account. [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985)
8. The system may delete the session cookie. [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Authentication is temporarily unavailable" (condition: RedisError or TimeoutError raised while taking OAuth state) [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) | Authentication is temporarily unavailable |  | [BR-ACC-37](fn-rules--cap-b5c9ffed) |
| E2 | Rejected with "Invalid email identifier" when the email identifier, after trimming and lowercasing, is longer than 320 characters, does not contain exactly one '@' sign, or contains any whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) | Invalid email identifier |  | [BR-GEN-63](fn-rules--cap-gen) |
| E3 | Rejected with "Invalid email identifier" when the email identifier has an empty local part, an empty domain, or a local part longer than 64 characters [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) | Invalid email identifier |  | [BR-GEN-77](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication state changed; retry the request" when the database reports nowait lock contention with SQLSTATE "55P03" while locking the owner or session [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-57](fn-rules--cap-gen) |
| E5 | Rejected with "Authentication required" when the login session is missing, belongs to a different owner than the given owner, or its expiry time has passed [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required |  | [BR-GEN-47](fn-rules--cap-gen) |
| E6 | Rejected with "Reauthentication required" when the time since the owner's last successful password check is missing, negative, or more than 5 minutes [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) | Reauthentication required |  | [BR-GEN-45](fn-rules--cap-gen) |
| E7 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-79](fn-rules--cap-gen) |


## Postconditions

- The system creates or updates the Google sign-in link for the account. [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985)
- The system may delete the session cookie. [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

## Business Rules

[BR-ACC-02](fn-rules--cap-b5c9ffed), [BR-ACC-04](fn-rules--cap-b5c9ffed), [BR-ACC-05](fn-rules--cap-b5c9ffed), [BR-ACC-09](fn-rules--cap-b5c9ffed), [BR-ACC-10](fn-rules--cap-b5c9ffed), [BR-ACC-11](fn-rules--cap-b5c9ffed), [BR-ACC-13](fn-rules--cap-b5c9ffed), [BR-ACC-14](fn-rules--cap-b5c9ffed), [BR-ACC-15](fn-rules--cap-b5c9ffed), [BR-ACC-19](fn-rules--cap-b5c9ffed), [BR-ACC-20](fn-rules--cap-b5c9ffed), [BR-ACC-23](fn-rules--cap-b5c9ffed), [BR-ACC-24](fn-rules--cap-b5c9ffed), [BR-ACC-26](fn-rules--cap-b5c9ffed), [BR-ACC-29](fn-rules--cap-b5c9ffed), [BR-ACC-30](fn-rules--cap-b5c9ffed), [BR-ACC-37](fn-rules--cap-b5c9ffed), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-107](fn-rules--cap-gen), [BR-GEN-108](fn-rules--cap-gen), [BR-GEN-110](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-45](fn-rules--cap-gen), [BR-GEN-47](fn-rules--cap-gen), [BR-GEN-57](fn-rules--cap-gen), [BR-GEN-63](fn-rules--cap-gen), [BR-GEN-77](fn-rules--cap-gen), [BR-GEN-79](fn-rules--cap-gen), [BR-GEN-81](fn-rules--cap-gen) [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005)

## Test Scenarios

- [Test Scenarios: Account deletion and recovery](fn-tests--cap-b5c9ffed) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Traceability

| Item | Code |
|---|---|
| S1 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| S2 | `_google_userinfo_valid` [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) |
| S3 | `google_callback` [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) |
| S4 | `google_callback` [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) |
| S5 | `google_callback` [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) |
| S6 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) |
| S7 | `_google_link_branch` [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) |
| S8 | `_google_link_branch` [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991) |
| E1 | `_consume_google_state` [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) |
| E2 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E3 | `normalize_account_email` [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) |
| E4 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E5 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E6 | `_require_recent_reauthentication` [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| E7 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| UC-ACC-03 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
