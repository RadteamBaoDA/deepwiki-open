# UC-OWN-02: Check owner setup status

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-02 | External client calls GET /api/v1/auth/setup-status. | External client | GET /api/v1/auth/setup-status | confirmed [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |

## Main Flow

1. The external client requests the current owner setup status from the system. [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)

## Business Rules

[BR-GEN-82](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-85](fn-rules--cap-gen) [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30) [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)

## Test Scenarios

- [Test Scenarios: Account authentication and owner bootstrap](fn-tests--cap-9056fbe1) [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-02 | `setup_status` [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |

> Coverage: the analysed code path for this use case is incomplete.
