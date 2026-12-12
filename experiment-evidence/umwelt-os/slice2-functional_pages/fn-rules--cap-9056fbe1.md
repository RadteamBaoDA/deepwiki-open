# Business Rules: Owner

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-OWN-01 | Requests from an origin that fails the allowed-origin check are rejected with 'Origin is not allowed'. [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) | validation | — |  |
| BR-OWN-02 | Requests are rejected with 'CSRF token is invalid' when the CSRF cookie and submitted token do not validate against the settings. [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) | validation | — |  |
| BR-OWN-03 | "Owner setup is not configured" is returned when no owner setup token has been configured. [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) | validation | — |  |
| BR-OWN-04 | Setting a password requires a real password hash, and an empty value is rejected with 'A real password hash is required'. [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) | validation | — |  |
| BR-OWN-05 | Setup is refused with 'Setup token is invalid' when the supplied setup token is missing or does not match the configured token. [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-OWN-01 | `guard:create_owner:261` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| BR-OWN-02 | `guard:create_owner:266` [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) |
| BR-OWN-03 | `guard:create_owner:259` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| BR-OWN-04 | `guard:provision_bootstrap_account_in_uow:password-hash-missing` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| BR-OWN-05 | `guard:create_owner:263` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
