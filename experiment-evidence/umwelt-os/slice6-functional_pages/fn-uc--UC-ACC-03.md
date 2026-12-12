# UC-ACC-03: Preview account deletion effects

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-ACC-03 [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Goal: An external client can see what deleting a user account would affect before any deletion is accepted. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Actors: External client [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Trigger: GET /api/v1/auth/account/deletion-preview [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Confidence: inferred [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

## Preconditions

- Requires account. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

## Main Flow

1. The External client requests a preview of the effects of deleting the account. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

## Business Rules

- BR-ACC-02: Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)

## Test Scenarios

- [Test Scenarios: Resumable password-confirmed account deletion](fn-tests--cap-b5c9ffed) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

## Traceability

| Item | Code |
|---|---|
| S1 | `preview_account_deletion` [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-ACC-03 | `preview_account_deletion` [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |

> Coverage: the analysed code path for this use case is incomplete.
