# Business Rules: Owner authentication and account access management

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-OWN-01 | Requests from origins not permitted by the system settings are rejected with "Origin is not allowed". [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) | validation | — |  |
| BR-OWN-02 | Requests whose CSRF token does not match the stored cookie or the expected token are rejected with "CSRF token is invalid". [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) | validation | — |  |
| BR-OWN-03 | If no owner setup token is configured, the request is rejected with "Owner setup is not configured". [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) | validation | — |  |
| BR-OWN-04 | An owner account can only be set up with a real password hash, so an empty value is rejected as "A real password hash is required". [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) | validation | — |  |
| BR-OWN-05 | Setup is allowed only when a setup token is supplied and matches the configured token, otherwise "Setup token is invalid" is returned. [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-OWN-01 | `guard:create_owner:261` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| BR-OWN-02 | `guard:create_owner:266` [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) |
| BR-OWN-03 | `guard:create_owner:259` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| BR-OWN-04 | `guard:provision_bootstrap_account_in_uow:password-hash-missing` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| BR-OWN-05 | `guard:create_owner:263` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
