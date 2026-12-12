# UC-OWN-01: Set up the owner account

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-01 | The system creates Account owner. | Visitor | POST /api/v1/auth/setup | inferred [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  participant d1 as Data Owner
  a1->>s1: Set up the owner account
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks configured token
  s1->>d1: creates
  s1-->>a1: result
  break rejected
  s1-->>a1: Owner setup is not configured
  end
  break rejected
  s1-->>a1: Origin is not allowed
  end
  break rejected
  s1-->>a1: Setup token is invalid
  end
  break rejected
  s1-->>a1: CSRF token is invalid
  end
  Note over s1: 5 more exceptions: see table
```

[auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Main Flow

1. A visitor submits the owner setup request. [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
2. The system checks that the display name passes its custom check and is at most 200 characters long, and that the password is between 12 and 128 characters long. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
3. The system checks that the setup request is well formed. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
4. The system checks that owner setup is configured with a setup token, and rejects the request if it is not. [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
5. The system checks that the request origin is allowed and rejects the request if it is not. [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262)
6. The system checks that the submitted setup token matches the configured token and rejects the request if it is missing or invalid. [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264)
7. The system creates the account owner record. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Owner setup is not configured" when the configured setup token is empty [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) | Owner setup is not configured |  | [BR-OWN-08](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Origin is not allowed" when the origin is not allowed [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) | Origin is not allowed |  | [BR-OWN-06](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "Setup token is invalid" when the setup token header is missing or does not match the configured setup token [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) | Setup token is invalid |  | [BR-OWN-10](fn-rules--cap-9056fbe1) |
| E4 | Rejected with "CSRF token is invalid" when the CSRF token is invalid [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) | CSRF token is invalid |  | [BR-OWN-07](fn-rules--cap-9056fbe1) |
| E5 | Rejected with "CSRF protection is not configured" when the configured CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-79](fn-rules--cap-gen) |
| E6 | Rejected with "Too many authentication attempts" when more than 5 attempts come from the same address, or a non-login action has more than 20 attempts globally [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts |  | [BR-GEN-89](fn-rules--cap-gen) |
| E7 | Rejected with "A real password hash is required" when the password hash is empty [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) | A real password hash is required |  | [BR-OWN-09](fn-rules--cap-9056fbe1) |
| E8 | Rejected with "Owner is already configured" when the database error reports an owner conflict from a competing setup [auth/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L279-L280) | Owner is already configured |  | [BR-OWN-05](fn-rules--cap-9056fbe1) |
| E9 | If the password is not between 12 and 128 characters, the request is rejected with the message "Password must contain 12 to 128 characters". [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370) | Password must contain 12 to 128 characters |  | [BR-GEN-20](fn-rules--cap-gen) |


## Postconditions

- The system creates the account owner record. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

## Business Rules

[BR-GEN-107](fn-rules--cap-gen), [BR-GEN-108](fn-rules--cap-gen), [BR-GEN-110](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-73](fn-rules--cap-gen), [BR-GEN-79](fn-rules--cap-gen), [BR-GEN-89](fn-rules--cap-gen), [BR-OWN-01](fn-rules--cap-9056fbe1), [BR-OWN-02](fn-rules--cap-9056fbe1), [BR-OWN-03](fn-rules--cap-9056fbe1), [BR-OWN-04](fn-rules--cap-9056fbe1), [BR-OWN-05](fn-rules--cap-9056fbe1), [BR-OWN-06](fn-rules--cap-9056fbe1), [BR-OWN-07](fn-rules--cap-9056fbe1), [BR-OWN-08](fn-rules--cap-9056fbe1), [BR-OWN-09](fn-rules--cap-9056fbe1), [BR-OWN-10](fn-rules--cap-9056fbe1) [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30) [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)

## Test Scenarios

- [Test Scenarios: Account authentication and initial owner setup](fn-tests--cap-9056fbe1) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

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
| E7 | `provision_bootstrap_account_in_uow` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| E8 | `create_owner` [auth/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L279-L280) |
| E9 | `recover_bootstrap_account_in_uow` [auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370) |
| UC-OWN-01 | `create_owner` [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
