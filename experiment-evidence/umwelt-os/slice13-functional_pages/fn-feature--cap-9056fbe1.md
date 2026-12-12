# Account authentication and initial owner setup

## What It Is For

The feature records the first administrator of the system as the owner identity. [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) Setup creates that owner account, so the system has a single administrator who can then manage goals and tasks. - **Owner account creation:** Completing setup creates the owner account record. [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) - **Display name rules:** The setup display name must pass a custom validation check and be no longer than 200 characters. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) - **Password rules:** The setup password must be between 12 and 128 characters long. [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) - **Duplicate setup protection:** If a competing setup attempt has already created an owner, the new attempt is rejected with a message that the owner is already configured. [auth/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L279-L280) - **Trusted origin check:** Requests from origins that are not allowed are rejected. [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) - **Security token check:** Requests with an invalid security token are rejected to protect against forged requests. [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) - **Setup token configuration:** If the setup token is not configured, setup is refused until an administrator configures it. [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)

```mermaid
flowchart LR
  u1["Check initial owner setup status"]
  a1("External client")
  u2["Set up the owner account"]
  a2("Visitor")
  e1[("Owner")]
  a1 --> u1
  a2 --> u2
  u2 -->|"C"| e1
```

[auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Who Uses It

- User
- Visitor

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-OWN-02 | Check initial owner setup status | External client calls GET /api/v1/auth/setup-status. | GET /api/v1/auth/setup-status | [Open](fn-uc--UC-OWN-02) [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-01 | Set up the owner account | The system creates Account owner. | POST /api/v1/auth/setup | [Open](fn-uc--UC-OWN-01) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |

## Data

```mermaid
erDiagram
  e1["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
```

[auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## Rules

The business rules of this feature are listed in [Business Rules: Account authentication and initial owner setup](fn-rules--cap-9056fbe1): 10 validation [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36).

## Traceability

| Use case | Code |
|---|---|
| UC-OWN-02 | `setup_status` [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-01 | `create_owner` [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
