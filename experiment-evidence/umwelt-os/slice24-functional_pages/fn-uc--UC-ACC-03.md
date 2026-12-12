# UC-ACC-03: Preview account deletion consequences

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ACC-03 | Signed-in user calls GET /api/v1/auth/account/deletion-preview. | Signed-in user | GET /api/v1/auth/account/deletion-preview | inferred [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |

## Preconditions

- Requires account. [auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62)

## Main Flow

1. The signed-in user requests a preview of the consequences of erasing their account. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

## Business Rules

[BR-ACC-02](fn-rules--cap-b5c9ffed) [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)

## Test Scenarios

- [Test Scenarios: Account deletion with durable recovery](fn-tests--cap-b5c9ffed) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

## Traceability

| Item | Code |
|---|---|
| S1 | `preview_account_deletion` [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-ACC-03 | `preview_account_deletion` [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |

> Coverage: the analysed code path for this use case is incomplete.
