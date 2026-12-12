# UC-GOO-02: Unlink Google sign-in from account

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOO-02 | Let an account owner remove the Google sign-in linked to their account while keeping at least one way to sign in. | User with account write access | POST /api/v1/auth/google/unlink | inferred [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |

- Side effects: identity [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data AuthSession
  participant d2 as Data Owner
  participant d3 as Data GoogleIdentity
  participant d4 as Data
  a1->>s1: Unlink Google sign-in from account
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: reads
  s1->>s1: checks identity
  s1->>s1: checks owner password hash
  s1->>d3: deletes
  s1->>d4: deletes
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
  Note over s1: 3 more exceptions: see table
```

[auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

## Preconditions

- Requires account write. [auth/routes.py:1136-1136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1136-L1136)

## Main Flow

1. A user with account write access submits a request to unlink their Google sign-in. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
2. The system checks that the request does not break this rule: Authentication required. [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520)
3. The system reads the current auth session and the account owner. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system checks that the request does not break this rule: Google account is not linked. [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
5. The system checks that the request does not break this rule: Cannot remove the last sign-in method. [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)
6. The system deletes the Google Sign-In Link from the owner's account. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Authentication state changed; retry the request" when an exception in the cause chain of the DBAPI error has a sqlstate attribute equal to "55P03" [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-35](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication required" when no account is found for the session [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required |  | [BR-GEN-27](fn-rules--cap-gen) |
| E3 | Rejected with "CSRF token is invalid" when the request origin is not allowed or the CSRF token is not valid for the owner session (only when `body.purpose in {"login", "invitation"}`) [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid |  | [BR-GEN-25](fn-rules--cap-gen) |
| E4 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is not configured [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-46](fn-rules--cap-gen) |
| E5 | Rejected with "Reauthentication required" when no successful password check is recorded, or it lies in the future, or it is more than 5 minutes old [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) | Reauthentication required |  | [BR-GEN-30](fn-rules--cap-gen) |
| E6 | Rejected with "Google account is not linked" when the Google account link is not found for the owner [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) | Google account is not linked |  | [BR-GOO-06](fn-rules--cap-0a5fe730) |
| E7 | Rejected with "Cannot remove the last sign-in method" when the owner has no password set, so unlinking would remove the last sign-in method [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) | Cannot remove the last sign-in method |  | [BR-GOO-11](fn-rules--cap-0a5fe730) |


## Postconditions

- The system deletes the Google Sign-In Link from the owner's account. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

## Business Rules

[BR-GEN-01](fn-rules--cap-gen), [BR-GEN-25](fn-rules--cap-gen), [BR-GEN-27](fn-rules--cap-gen), [BR-GEN-28](fn-rules--cap-gen), [BR-GEN-30](fn-rules--cap-gen), [BR-GEN-34](fn-rules--cap-gen), [BR-GEN-35](fn-rules--cap-gen), [BR-GEN-43](fn-rules--cap-gen), [BR-GEN-46](fn-rules--cap-gen), [BR-GEN-48](fn-rules--cap-gen), [BR-GEN-64](fn-rules--cap-gen), [BR-GEN-65](fn-rules--cap-gen), [BR-GEN-67](fn-rules--cap-gen), [BR-GOO-06](fn-rules--cap-0a5fe730), [BR-GOO-11](fn-rules--cap-0a5fe730) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217)

## Test Scenarios

- [Test Scenarios: Identity, session and account access control](fn-tests--cap-0a5fe730) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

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
| E3 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E4 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E5 | `_require_recent_reauthentication` [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| E6 | `google_unlink` [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) |
| E7 | `google_unlink` [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) |
| UC-GOO-02 | `google_unlink` [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
