# Business Rules: Authentication and Account Management

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-VXX-01 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) | validation | — |  |
| BR-VXX-02 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-VXX-01 | `_login_precheck:lock_active` Condition: `isinstance(remaining, int) and remaining > 0` [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) |
| BR-VXX-02 | `login:csrf_valid` Condition: `not _valid_csrf(request.cookies.get(CSRF_COOKIE), csrf_token, settings)` [core/auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) |
