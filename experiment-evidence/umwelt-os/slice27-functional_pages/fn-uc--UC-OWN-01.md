# UC-OWN-01: POST /api/v1/auth/setup Account Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-01 | The system creates Account Owner. | Visitor | POST /api/v1/auth/setup | inferred [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  participant d1 as Data Owner
  a1->>s1: POST /api/v1/auth/setup Account Owner
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks configured token
  s1->>d1: creates
  s1-->>a1: result
  break Owner setup is not configured
  s1-->>a1: Owner setup is not configured
  end
  break Origin is not allowed
  s1-->>a1: Origin is not allowed
  end
  break Setup token is invalid
  s1-->>a1: Setup token is invalid
  end
  break CSRF token is invalid
  s1-->>a1: CSRF token is invalid
  end
  Note over s1: 4 more exceptions: see table
```

[auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Main Flow

1. The visitor submits the first-run owner setup request. [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
2. The system checks that the password is between 12 and 128 characters long and that the display name is at most 200 characters long and passes the display name check. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
3. The system checks the setup request. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
4. The system checks that the request does not break this rule: BR-OWN-09: Rejected with "Owner setup is not configured" when no setup token is configured. [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
5. The system checks that the request does not break this rule: BR-GEN-33: Rejected with "Origin is not allowed" when `not _origin_allowed(origin, settings)`. [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262)
6. The system checks that the request does not break this rule: BR-OWN-11: Rejected with "Setup token is invalid" when the setup token is missing or does not match the configured token. [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264)
7. The system creates the owner account. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Owner setup is not configured" when no setup token is configured [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) | Owner setup is not configured | — | [BR-OWN-09](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Origin is not allowed" when `not _origin_allowed(origin, settings)` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) | Origin is not allowed | — | [BR-GEN-33](fn-rules--cap-gen) |
| E3 | Rejected with "Setup token is invalid" when the setup token is missing or does not match the configured token [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) | Setup token is invalid | — | [BR-OWN-11](fn-rules--cap-9056fbe1) |
| E4 | Rejected with "CSRF token is invalid" when the CSRF cookie and submitted CSRF token are not valid [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) | CSRF token is invalid | — | [BR-GEN-34](fn-rules--cap-gen) |
| E5 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is not configured [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured | — | [BR-GEN-62](fn-rules--cap-gen) |
| E6 | Rejected with "Too many authentication attempts" when the attempt count for the caller's address is above 5, or the action is not login and the global attempt count is above 20 [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts | — | [BR-GEN-72](fn-rules--cap-gen) |
| E7 | Rejected with "The request could not be completed" (HTTP 500) when the password_hash value is empty [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49)  | 500: The request could not be completed | — | [BR-OWN-10](fn-rules--cap-9056fbe1) |
| E8 | Rejected with "Owner is already configured" when the integrity error is an owner conflict [auth/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L279-L280) | Owner is already configured | — | [BR-OWN-07](fn-rules--cap-9056fbe1) |


## Postconditions

- The system creates the owner account. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

## Business Rules

[BR-GEN-33](fn-rules--cap-gen), [BR-GEN-34](fn-rules--cap-gen), [BR-GEN-49](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-62](fn-rules--cap-gen), [BR-GEN-72](fn-rules--cap-gen), [BR-GEN-82](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-85](fn-rules--cap-gen), [BR-OWN-01](fn-rules--cap-9056fbe1), [BR-OWN-02](fn-rules--cap-9056fbe1), [BR-OWN-05](fn-rules--cap-9056fbe1), [BR-OWN-06](fn-rules--cap-9056fbe1), [BR-OWN-07](fn-rules--cap-9056fbe1), [BR-OWN-09](fn-rules--cap-9056fbe1), [BR-OWN-10](fn-rules--cap-9056fbe1), [BR-OWN-11](fn-rules--cap-9056fbe1) [auth/dependencies.py:207-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L207-L208) [auth/routes.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L311-L312)

## Test Scenarios

- [Test Scenarios: First-run owner setup and bootstrap](fn-tests--cap-9056fbe1) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Traceability

| Item | Code |
|---|---|
| S1 | — [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| S2 | — [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| S3 | — [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| S4 | `create_owner` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| S5 | `create_owner` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| S6 | `create_owner` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
| S7 | `provision_bootstrap_account_in_uow` [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) |
| E1 | `create_owner` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| E2 | `create_owner` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| E3 | `create_owner` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
| E4 | `create_owner` [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) |
| E5 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E6 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E7 | `provision_bootstrap_account_in_uow` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49)  |
| E8 | `create_owner` [auth/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L279-L280) |
| UC-OWN-01 | `create_owner` [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
