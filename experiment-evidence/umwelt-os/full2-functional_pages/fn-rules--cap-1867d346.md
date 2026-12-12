# Business Rules: Personal data connectors and agent orchestration

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-CON2-01 | Rejected with "Connector source not found" when the grant's provider differs from the source's provider, its workspace differs from the scope's workspace, or its owner differs from the scope's user [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) | validation | — |  |
| BR-CON2-02 | Rejected with "Workspace owner required" when multi-workspace mode is enabled and the scope role is anything other than owner (state owner; roles owner, scope role, workspace owner) [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-CON2-01 | `grant_owner_mismatch` [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) |
| BR-CON2-02 | `workspace_owner_required` [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688) |
