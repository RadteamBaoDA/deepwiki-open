# Business Rules: Authentication and session management

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-AUT-01 | The condition of this rule could not be worded in business terms. [core/auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) | validation | domain |  |
| BR-AUT-02 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) | validation | — |  |
| BR-AUT-03 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) | validation | — |  |
| BR-AUT-04 | The condition of this rule could not be worded in business terms. [core/auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-AUT-01 | `validation:AccountSessionRef.token_hash:custom` Condition: `tokenhash custom` [core/auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| BR-AUT-02 | `revoke_session:current_session` Condition: `auth_session.token_hash.startswith(session_id)` [core/auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) |
| BR-AUT-03 | `revoke_session:no_rows_deleted` Condition: `getattr(result, "rowcount", 0) or 0` [core/auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) |
| BR-AUT-04 | `revoke_session:session_id_length` Condition: `len(session_id) != 16` [core/auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) |
