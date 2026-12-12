# Business Rules: External Data Source Collection

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-CON-01 | Attempt must be at most 5 [connectors/collection_schemas.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L46-L46) | validation | api |  |
| BR-CON-02 | Attempt must be at least 1 [connectors/collection_schemas.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L46-L46) [entities/models.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L415-L415) | validation | api, db | Inconsistency |
| BR-CON-03 | Backend revision must be at least 1 [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33) | validation | api |  |
| BR-CON-04 | Rejected with "Google access changed; reconnect or reload the source" [connectors/oauth_routes.py:753-768](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L753-L768) | validation | — |  |
| BR-CON-05 | Rejected when the grant row fences differ from the current source generation, connector revision, scope hash, origin or path prefix [service/scope.py:481-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L481-L489) | validation | — |  |
| BR-CON-06 | Rejected with "Connector source not found" when the grant provider differs from the source provider, its workspace differs from the scope workspace, or its owner differs from the scope user [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) | validation | — |  |
| BR-CON-07 | Rejected with "Instance operator required" when the operator is not an instance operator [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857) | validation | — |  |
| BR-CON-08 | Rejected with "n8n workflow create response omitted its ID" when the identifier is not text or is empty [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362) | validation | — |  |
| BR-CON-09 | Rejected with "n8n workflow response is invalid" when the find workflows request body is not a JSON object [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348) | validation | — |  |
| BR-CON-10 | Rejected with "n8n workflow lookup returned an invalid list" when the workflows value is not a list [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325) | validation | — |  |
| BR-CON-11 | Rejected when the owner differs from the connector actor [service/scope.py:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L457-L458) | validation | — |  |
| BR-CON-12 | Rejected with "n8n workflow lookup exceeded its pagination bound" when the page is 19 [connectors/n8n.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L334-L335) | validation | — |  |
| BR-CON-13 | Rejected with "Parent selection is only valid for Drive" [connectors/oauth_routes.py:918-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L918-L919) | validation | — |  |
| BR-CON-14 | Rejected with "Workspace owner required" when multi-workspace is enabled and the scope role is not owner (state owner; roles: owner, scope role, workspace owner) [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688) | validation | — |  |
| BR-CON-15 | Rejected with "Connector changed; reload before discovering Google data" when the source generation is not the expected generation, or the row's desired revision is not the expected revision [connectors/oauth_routes.py:742-745](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L742-L745) | validation | — |  |
| BR-CON-16 | Rejected with "MCP collector bearer is valid only for MCP sources" when the source type is not the MCP collection provider [connectors/routes.py:1411-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1411-L1414) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-CON-01 | `attempt (max)` [connectors/collection_schemas.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L46-L46) |
| BR-CON-02 | `attempt (min)`, `entity_extraction_work.attempt (min)` [connectors/collection_schemas.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L46-L46) [entities/models.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L415-L415) |
| BR-CON-03 | `backend_revision (min)` [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33) |
| BR-CON-04 | `discovery_grant_invalid` [connectors/oauth_routes.py:753-768](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L753-L768) |
| BR-CON-05 | `guard.resolve_agent_browser_scope.fence_mismatch` [service/scope.py:481-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L481-L489) |
| BR-CON-06 | `grant_owner_mismatch` [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) |
| BR-CON-07 | `review_provider_terms:instance_operator` [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857) |
| BR-CON-08 | `guard.create_workflow.missing_id` [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362) |
| BR-CON-09 | `guard.get_workflow.invalid_response` [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348) |
| BR-CON-10 | `guard.find_workflows.invalid_list` [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325) |
| BR-CON-11 | `guard.resolve_agent_browser_scope.owner_mismatch` [service/scope.py:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/scope.py#L457-L458) |
| BR-CON-12 | `guard.find_workflows.page_bound` [connectors/n8n.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L334-L335) |
| BR-CON-13 | `parent selection for non-Drive provider` [connectors/oauth_routes.py:918-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L918-L919) |
| BR-CON-14 | `workspace_owner_required` [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688) |
| BR-CON-15 | `discovery_source_revision_changed` [connectors/oauth_routes.py:742-745](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L742-L745) |
| BR-CON-16 | `mcp-bearer-source-type` [connectors/routes.py:1411-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1411-L1414) |
