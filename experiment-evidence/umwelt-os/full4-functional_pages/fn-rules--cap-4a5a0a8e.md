# Business Rules: AI Model and Privacy Settings

## Rules

| Class | Rules |
|---|---|
| validation | 17 |
| calculation | 1 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-MOD-01 | Ai settings expected revision must be at least 1 [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) | validation | api |  |
| BR-MOD-02 | Viz router expected revision must be at least 1 [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286) | validation | api |  |
| BR-MOD-03 | Viz router provider id must be at most 32 characters long [settings/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L288-L288) | validation | api |  |
| BR-MOD-04 | Privacy settings reasoning destinations may contain at most 8 items [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145) | validation | api |  |
| BR-MOD-05 | Request timeout (seconds) has a value limit [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52) | validation | api, db |  |
| BR-MOD-06 | Rejected with "Multi-workspace execution is disabled" when the actor is not account 1 and multi-workspace execution is not enabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) | validation | — |  |
| BR-MOD-07 | Rejected with "Visualization router settings changed; test again" when the current visualization router revision differs from the resolved revision [settings/routes.py:706-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L706-L709) | validation | — |  |
| BR-MOD-08 | Rejected when no API key is available either in the request or as the stored OpenRouter key (code credential_required) [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791) | validation | — |  |
| BR-MOD-09 | Rejected with "n8n workflow create response omitted its ID" when the returned workflow identifier is not a non-empty string [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362) | validation | — |  |
| BR-MOD-10 | Rejected with "Unknown or empty model role mapping" when the model role mapping is empty or includes a role that is not a known model role [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322) | validation | — |  |
| BR-MOD-11 | Rejected when the visualization router does not allow remote use (code consent_required) [settings/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L682-L683) | validation | — |  |
| BR-MOD-12 | Rejected when the visualization router is of the internal kind (code internal_router) [settings/routes.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L680-L681) | validation | — |  |
| BR-MOD-13 | Rejected when the visualization router is of a keyed kind and either its API key or its base URL is missing [settings/routes.py:692-695](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L692-L695) | validation | — |  |
| BR-MOD-14 | Rejected when the typesafe router has no typesafe key (code credential_required) [settings/routes.py:563-564](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L563-L564) | validation | — |  |
| BR-MOD-15 | Rejected with "Explicit owner scope is required" (condition: scope is not internal job scope and not (workspace context with role owner)) [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18) | validation | — |  |
| BR-MOD-16 | Rejected with "Cache scope does not match execution configuration" when the workspace, actor, or membership revision of the access scope differs from that of the stored execution configuration [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28) | validation | — |  |
| BR-MOD-17 | Rejected with "Explicit configured feature flag is required" when the configured multi-workspace feature flag is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20) | validation | — |  |
| BR-MOD-18 | Allow remote visualization routing is calculated as value.kind !== 'internal' && value.allow_remote_visualization_routing. [settings/viz-router-card.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L81-L81) | calculation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-MOD-01 | `AISettingsUpdate.expected_revision (min)` [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) |
| BR-MOD-02 | `VizRouterUpdate.expected_revision (min)` [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286) |
| BR-MOD-03 | `VizRouterUpdate.provider_id (max_length)` [settings/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L288-L288) |
| BR-MOD-04 | `PrivacySettings.reasoning_destinations (max_length)` [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145) |
| BR-MOD-05 | `AISettingsUpdate.request_timeout_seconds (range)`, `request_timeout_seconds (range)` [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52) |
| BR-MOD-06 | `validate_capability_scope:guard:21-22` [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) |
| BR-MOD-07 | `guard:test_viz_router.recheck_config:706` [settings/routes.py:706-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L706-L709) |
| BR-MOD-08 | `guard:discover_viz_decision_models:790` [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791) |
| BR-MOD-09 | `guard.create_workflow.missing_id` [connectors/n8n.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L361-L362) |
| BR-MOD-10 | `patch_models:unknown-or-empty-role-mapping` [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322) |
| BR-MOD-11 | `guard:test_viz_router:682` [settings/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L682-L683) |
| BR-MOD-12 | `guard:test_viz_router:680` [settings/routes.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L680-L681) |
| BR-MOD-13 | `guard:test_viz_router:692` [settings/routes.py:692-695](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L692-L695) |
| BR-MOD-14 | `guard:_test_typesafe_router:563` [settings/routes.py:563-564](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L563-L564) |
| BR-MOD-15 | `validate_capability_scope:guard:17-18` [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18) |
| BR-MOD-16 | `validate_capability_scope:guard:23-28` [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28) |
| BR-MOD-17 | `validate_capability_scope:guard:19-20` [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20) |
| BR-MOD-18 | `calc:allow_remote_visualization_routing` [settings/viz-router-card.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L81-L81) |
