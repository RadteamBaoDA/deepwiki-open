# UC-AUT-04: Unlink Google sign-in link

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-04 | The system deletes identity. | User with account write access | POST /api/v1/auth/google/unlink | inferred [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data identity
  a1->>s1: Unlink Google sign-in link
  s1->>s1: checks
  s1->>d1: reads
  s1->>s1: checks identity
  s1->>s1: checks owner password hash
  s1->>d2: deletes
  s1-->>a1: result
  break rejected
  s1-->>a1: Authentication state changed retry the…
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
  Note over s1: 5 more exceptions: see table
```

[auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

## Preconditions

- Requires account write. [auth/routes.py:1136-1136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1136-L1136)

## Main Flow

1. The user with account write access submits a request to unlink their Google sign-in link. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
2. The system checks that the request is authenticated and rejects it when no account owner is found. [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520)
3. The system reads the login session and the account owner. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system checks that a Google account is linked to the owner and rejects the request when none is linked. [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
5. The system checks that the owner still has a password set, so that at least one sign-in method remains, and rejects the request when none is set. [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)
6. The system deletes the linked Google sign-in identity from the account. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Authentication state changed; retry the request" when the database reports lock contention with error state "55P03" during a nowait owner or session lock [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-57](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication required" when the owner cannot be found for the stale session [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required |  | [BR-GEN-83](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication required" when the authentication session is missing, is not owned by the owner, or has expired [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required |  | [BR-GEN-47](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication required" when the owner has no active account under the current workspace setting [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required |  | [BR-GEN-48](fn-rules--cap-gen) |
| E5 | Rejected with "CSRF token is invalid" when CSRF checking is required and the CSRF cookie fails validation or the CSRF token does not match the session's stored CSRF hash [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid |  | [BR-GEN-51](fn-rules--cap-gen) |
| E6 | Rejected with "CSRF protection is not configured" when the configured signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-79](fn-rules--cap-gen) |
| E7 | Rejected with "Reauthentication required" when the owner's last password reauthentication is missing, lies in the future, or is more than five minutes old [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) | Reauthentication required |  | [BR-GEN-45](fn-rules--cap-gen) |
| E8 | Rejected with "Google account is not linked" when the owner has no linked Google account [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) | Google account is not linked |  | [BR-AUT-18](fn-rules--cap-fc749882) |
| E9 | Rejected with "Cannot remove the last sign-in method" when the owner has no password set, so removing the Google link would leave no sign-in method [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) | Cannot remove the last sign-in method |  | [BR-AUT-26](fn-rules--cap-fc749882) |


## Postconditions

- The system deletes the linked Google sign-in identity from the account. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

## Business Rules

[BR-AUT-18](fn-rules--cap-fc749882), [BR-AUT-26](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-107](fn-rules--cap-gen), [BR-GEN-108](fn-rules--cap-gen), [BR-GEN-110](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-45](fn-rules--cap-gen), [BR-GEN-47](fn-rules--cap-gen), [BR-GEN-48](fn-rules--cap-gen), [BR-GEN-51](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-57](fn-rules--cap-gen), [BR-GEN-73](fn-rules--cap-gen), [BR-GEN-79](fn-rules--cap-gen), [BR-GEN-81](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen) [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)

## Test Scenarios

- [Test Scenarios: Account and Session Management](fn-tests--cap-fc749882) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| S2 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| S3 | `_lock_auth_session` [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S4 | `google_unlink` [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) |
| S5 | `google_unlink` [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) |
| S6 | `google_unlink` [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148) |
| E1 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E2 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E3 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E4 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E5 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E6 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E7 | `_require_recent_reauthentication` [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| E8 | `google_unlink` [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) |
| E9 | `google_unlink` [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) |
| UC-AUT-04 | `google_unlink` [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
