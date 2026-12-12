# Business Rules: Owner setup and authentication

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-OWN-01 | Setup display name must pass its custom check [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) | validation | api |  |
| BR-OWN-02 | Setup display name must be at most 200 characters long [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) | validation | api |  |
| BR-OWN-03 | Setup password must be between 12 and 128 characters long [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) | validation | api |  |
| BR-OWN-04 | Setup password must be between 12 and 128 characters long [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) | validation | api |  |
| BR-OWN-05 | Rejected with "Origin is not allowed" when the origin is not allowed [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) | validation | — |  |
| BR-OWN-06 | Rejected with "CSRF token is invalid" when the CSRF token is not valid for the CSRF cookie value [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) | validation | — |  |
| BR-OWN-07 | Rejected with "Owner setup is not configured" when the configured setup token is missing [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) | validation | — |  |
| BR-OWN-08 | Rejected with "A real password hash is required" when no password is provided in the setup request [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) | validation | — |  |
| BR-OWN-09 | Rejected with "Setup token is invalid" when no setup token is supplied or the supplied setup token does not match the configured token [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-OWN-01 | `SetupRequest.display_name (custom)` [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) |
| BR-OWN-02 | `SetupRequest.display_name (max_length)` [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) |
| BR-OWN-03 | `SetupRequest.password (max_length)` [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| BR-OWN-04 | `SetupRequest.password (min_length)` [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| BR-OWN-05 | `guard:create_owner:261` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| BR-OWN-06 | `guard:create_owner:266` [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) |
| BR-OWN-07 | `guard:create_owner:259` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| BR-OWN-08 | `guard:provision_bootstrap_account_in_uow:password-hash-missing` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| BR-OWN-09 | `guard:create_owner:263` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
