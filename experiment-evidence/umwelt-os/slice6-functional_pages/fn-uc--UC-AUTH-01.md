# UC-AUTH-01: Issue anti-forgery token

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUTH-01 [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)
- Goal: An external client obtains an anti-forgery token only when the protection is properly configured. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)
- Actors: External client [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)
- Trigger: GET /api/v1/auth/csrf [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)
- Confidence: inferred [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

## Main Flow

1. The external client requests an anti-forgery token. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)
2. The system checks whether the anti-forgery signing secret is configured. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

## Alternative and Exception Flows

- If the signing secret is not configured, the system refuses the request with the message "CSRF protection is not configured". [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

## Business Rules

- BR-GEN-79: Rejected with "CSRF protection is not configured" when no secret is present [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

## Test Scenarios

- [Test Scenarios: User authentication and session management](fn-tests--cap-e4115d2f) [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

## Traceability

| Item | Code |
|---|---|
| S1 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| S2 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E1 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| UC-AUTH-01 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
