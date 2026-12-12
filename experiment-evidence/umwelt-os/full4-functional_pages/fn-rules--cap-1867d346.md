# Business Rules: External data source collection and connectors

## Rules

| Class | Rules |
|---|---|
| validation | 2 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-CON2-01 | Rejected with "Connector source not found" when an existing connector grant belongs to a different provider, workspace, or user than the source or the requester [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) | validation | — |  |
| BR-CON2-02 | Rejected with "Workspace owner required" [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-CON2-01 | `grant_owner_mismatch` [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) |
| BR-CON2-02 | `workspace_owner_required` [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688) |
