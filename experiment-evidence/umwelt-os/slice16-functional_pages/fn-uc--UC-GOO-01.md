# UC-GOO-01: GET /api/v1/auth/google/callback GoogleIdentity

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOO-01 | Let a user finish signing in or linking a Google account by validating the Google response and recording the matching Google identity. | Signed-in user | GET /api/v1/auth/google/callback | inferred [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |

- Side effects (conditional): google identity, Account Owner (email verified at), SESSION_COOKIE (email verified at) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data GoogleIdentity
  participant d3 as Data Owner , SESSION_COOKIE
  a1->>s1: GET /api/v1/auth/google/callback Google…
  s1->>s1: validates the request
  s1->>s1: checks transaction, purpose, binding, s…
  s1->>s1: checks userinfo
  s1->>d1: reads
  s1->>d2: writes
  opt may writes Owner , SESSION_COO…
  s1->>d3: writes
  end
  s1-->>a1: result
  break rejected
  s1-->>a1: Authentication is temporarily unavailab…
  end
  break rejected
  s1-->>a1: Redirect to /login?google=error or /kno…
  end
```

[auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Main Flow

1. The signed-in user is returned to the Google sign-in callback after Google responds. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
2. The system checks that the Google email is verified and that the Google subject identifier is at most 255 characters long. [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025)
3. The system verifies transaction, purpose, binding, settings. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
4. The system verifies userinfo. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
5. The system verifies userinfo. [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)
6. The system reads the Login Session and the Account Owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483)
7. The system creates or updates the google identity for the user. [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985)
8. The system may delete/update Account Owner, SESSION_COOKIE (email verified at). [auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988) [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Authentication is temporarily unavailable" (condition: RedisError or TimeoutError raised while taking OAuth state) [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) | Authentication is temporarily unavailable |  | [BR-GOO-19](fn-rules--cap-0a5fe730) |
| E2 | the step fails (6 checks) [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) | Redirect to /login?google=error or /knowledge/documents?google=error |  | — |


## Postconditions

- The system creates or updates the google identity for the user. [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985)
- The system may delete/update Account Owner, SESSION_COOKIE (email verified at). [auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988) [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

## Business Rules

[BR-GEN-01](fn-rules--cap-gen), [BR-GEN-33](fn-rules--cap-gen), [BR-GEN-63](fn-rules--cap-gen), [BR-GEN-82](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-85](fn-rules--cap-gen), [BR-GOO-01](fn-rules--cap-0a5fe730), [BR-GOO-02](fn-rules--cap-0a5fe730), [BR-GOO-03](fn-rules--cap-0a5fe730), [BR-GOO-04](fn-rules--cap-0a5fe730), [BR-GOO-05](fn-rules--cap-0a5fe730), [BR-GOO-07](fn-rules--cap-0a5fe730), [BR-GOO-08](fn-rules--cap-0a5fe730), [BR-GOO-09](fn-rules--cap-0a5fe730), [BR-GOO-10](fn-rules--cap-0a5fe730), [BR-GOO-12](fn-rules--cap-0a5fe730), [BR-GOO-13](fn-rules--cap-0a5fe730), [BR-GOO-14](fn-rules--cap-0a5fe730), [BR-GOO-15](fn-rules--cap-0a5fe730), [BR-GOO-16](fn-rules--cap-0a5fe730), [BR-GOO-17](fn-rules--cap-0a5fe730), [BR-GOO-18](fn-rules--cap-0a5fe730), [BR-GOO-19](fn-rules--cap-0a5fe730) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

## Test Scenarios

- [Test Scenarios: Authentication and account management](fn-tests--cap-0a5fe730) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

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
| S8 | `_google_link_branch` [auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988) [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991) |
| E1 | `_consume_google_state` [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) |
| E2 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| UC-GOO-01 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
