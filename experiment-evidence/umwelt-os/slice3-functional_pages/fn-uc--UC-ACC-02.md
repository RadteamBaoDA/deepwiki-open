# UC-ACC-02: Read account deletion progress

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-ACC-02 [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Goal: An external client can check the safe progress of a pending account deletion using only its receipt, even after the session has ended. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Actors: External client [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Trigger: GET /api/v1/auth/account/deletion-status [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Confidence: inferred [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Preconditions

- No precondition found in code. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Main Flow

1. An external client requests the current progress of an account deletion. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
2. The system checks the deletion operation and receipt token, and reports 'deletion_receipt_unavailable' when no matching operation is available. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

## Alternative and Exception Flows

- The system responds with 'deletion_receipt_unavailable' when no deletion operation exists for the receipt. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
- The system stops with the message 'invariant violated: token must not be None' when the receipt token is missing. [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

## Postconditions

- No change to data or messages found in code. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Business Rules

- BR-ACC-03: The condition of this rule could not be worded in business terms. [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)
- BR-ACC-06: When no deletion operation exists, the deletion receipt is unavailable and the message "deletion_receipt_unavailable" is returned. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
- BR-ACC-09: A deletion is treated as an invariant failure with the message "invariant violated: token must not be None" when the token is missing. [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

## Test Scenarios

- [Test Scenarios: Account deletion and erasure](fn-tests--cap-b5c9ffed) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Traceability

| Item | Code |
|---|---|
| S1 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| S2 | `account_deletion_status` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| E1 | `account_deletion_status` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| E2 | `account_deletion_status` [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| UC-ACC-02 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
