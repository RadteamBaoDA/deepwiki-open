# UC-ACC-02: Check account deletion status

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ACC-02 | The user can read the safe progress of an account deletion request using only the receipt token, even after the session has been revoked. | Visitor | GET /api/v1/auth/account/deletion-status | inferred [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  a1->>s1: Check account deletion status
  s1->>s1: checks operation
  s1-->>a1: result
  break http exception
  s1-->>a1: http exception
  end
```

[auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Main Flow

1. The visitor sends a GET request to /api/v1/auth/account/deletion-status to read the deletion progress. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
2. The system checks whether a deletion receipt operation is available for the receipt token, and the request is rejected when no operation is found. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when no account deletion operation is matched to the receipt token (code deletion_receipt_unavailable) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) | http exception | — | [BR-ACC-08](fn-rules--cap-b5c9ffed) |


## Business Rules

[BR-ACC-02](fn-rules--cap-b5c9ffed), [BR-ACC-08](fn-rules--cap-b5c9ffed) [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)

## Test Scenarios

- [Test Scenarios: Account deletion](fn-tests--cap-b5c9ffed) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Traceability

| Item | Code |
|---|---|
| S1 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| S2 | `account_deletion_status` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| E1 | `account_deletion_status` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| UC-ACC-02 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
