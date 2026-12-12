# UC-AUTH-01: Issue CSRF protection token

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTH-01 | Visitor calls GET /api/v1/auth/csrf. | Visitor | GET /api/v1/auth/csrf | inferred [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  a1->>s1: Issue CSRF protection token
  s1->>s1: checks secret
  s1-->>a1: result
  break CSRF protection is not configured
  s1-->>a1: CSRF protection is not configured
  end
```

[auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

## Main Flow

1. A visitor requests a CSRF token from the system. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)
2. The system checks that the request does not break this rule: BR-GEN-62: Rejected with "CSRF protection is not configured" when the CSRF signing secret is not configured. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is not configured [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured | — | [BR-GEN-62](fn-rules--cap-gen) |


## Business Rules

[BR-GEN-62](fn-rules--cap-gen) [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-e4115d2f) [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

## Traceability

| Item | Code |
|---|---|
| S1 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| S2 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E1 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| UC-AUTH-01 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
