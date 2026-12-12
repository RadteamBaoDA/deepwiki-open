# Business Rules: Owner bootstrap and account authentication

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-OWN-01 | The condition of this rule could not be worded in business terms. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) | validation | api |  |
| BR-OWN-02 | Display name must be at most 200 characters. [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) | validation | api |  |
| BR-OWN-03 | The request is rejected with the message "Origin is not allowed" when the request origin is not permitted by the system settings. [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) | validation | — |  |
| BR-OWN-04 | The request is rejected with the message "CSRF token is invalid" when the CSRF cookie and submitted token do not validly match. [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) | validation | — |  |
| BR-OWN-05 | "Owner setup is not configured" is returned when no owner setup token has been configured. [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) | validation | — |  |
| BR-OWN-06 | A real password hash is required, so an empty password hash is refused with "A real password hash is required". [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) | validation | — |  |
| BR-OWN-07 | The setup token must be supplied and must match the configured token, otherwise the request fails with "Setup token is invalid". [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-OWN-01 | `validation:SetupRequest.display_name:custom` Condition: `displayname custom` [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) |
| BR-OWN-02 | `validation:SetupRequest.display_name:max_length` [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) |
| BR-OWN-03 | `guard:create_owner:261` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| BR-OWN-04 | `guard:create_owner:266` [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) |
| BR-OWN-05 | `guard:create_owner:259` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| BR-OWN-06 | `guard:provision_bootstrap_account_in_uow:password-hash-missing` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| BR-OWN-07 | `guard:create_owner:263` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
