# Business Rules: Workspace AI and privacy settings

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-MOD-01 | Expected revision must be between 1 and 9007199254740991 [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) | validation | api |  |
| BR-MOD-02 | Expected revision must be between 1 and 9007199254740991 [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286) | validation | api |  |
| BR-MOD-03 | Provider id must be between 1 and 32 characters long [settings/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L288-L288) | validation | api |  |
| BR-MOD-04 | Providers (comma separated) may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195) | validation | api |  |
| BR-MOD-05 | Reasoning destinations may contain at most 8 items [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145) | validation | api |  |
| BR-MOD-06 | Request timeout (seconds) has a value limit [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52) | validation | api, db | Inconsistency |
| BR-MOD-07 | Rejected with "Web search endpoint host is not allowed by deployment policy" when the authority, with the port included only when it is not the default port, is not among the allowed hosts [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265) | validation | — |  |
| BR-MOD-08 | Rejected with "Multi-workspace execution is disabled" when the acting user is not user 1 and multi-workspace mode is not enabled; states: disabled [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) | validation | — |  |
| BR-MOD-09 | Rejected with "Configure and permit a remote embedding model first" when the authority check does not permit the request [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229) | validation | — |  |
| BR-MOD-10 | Rejected with "Visualization router settings changed; test again" when the current revision differs from the resolved revision [settings/routes.py:706-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L706-L709) | validation | — |  |
| BR-MOD-11 | The condition of this rule could not be worded in business terms. (code credential_required) [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459) | validation | — |  |
| BR-MOD-12 | Rejected when the request does not produce an API error with status 409 [settings/embedding-dimensions.tsx:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L56-L56) | validation | — |  |
| BR-MOD-13 | Rejected with "Index generation is not available" when the generation is missing for a search or reindex request [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243) | validation | — |  |
| BR-MOD-14 | Rejected with "Web search endpoint is invalid" when the host value cannot be parsed as an IP address [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257) | validation | — |  |
| BR-MOD-15 | The condition of this rule could not be worded in business terms. (code credential_required) [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791) | validation | — |  |
| BR-MOD-16 | Rejected when the query length is greater than the web query maximum character limit (code query_too_long) [chat/web_search.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L108-L109) | validation | — |  |
| BR-MOD-17 | Rejected with "Configure a gateway credential first" when no credential is provided and the connection is not local [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258) | validation | — |  |
| BR-MOD-18 | Rejected when there is no document, or its expiry time is no later than the current time [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112) | validation | — |  |
| BR-MOD-19 | Rejected when no query is provided (code empty_query) [chat/web_search.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L106-L107) | validation | — |  |
| BR-MOD-20 | Rejected when the web search editor response is successful [chat/web_search.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L326-L327) | validation | — |  |
| BR-MOD-21 | Rejected with "Unknown or empty model role mapping" when the list of model roles is empty, or it includes a role that is not one of the allowed model roles [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322) | validation | — |  |
| BR-MOD-22 | Rejected with "Web search endpoint is invalid" when the origin's scheme is not an allowed scheme, or the origin has no raw host, or the origin has userinfo [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251) | validation | — |  |
| BR-MOD-23 | The condition of this rule could not be worded in business terms. [chat/web_search.py:361-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L361-L364) | validation | — |  |
| BR-MOD-24 | Rejected when the resolved configuration does not allow remote access (code consent_required) [settings/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L682-L683) | validation | — |  |
| BR-MOD-25 | Rejected when the resolved kind is internal (code internal_router) [settings/routes.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L680-L681) | validation | — |  |
| BR-MOD-26 | Rejected when the resolved kind is a public keyed kind and the resolved entry lacks either an API key or a base URL [settings/routes.py:692-695](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L692-L695) | validation | — |  |
| BR-MOD-27 | Rejected when the resolved typesafe key is absent or empty (code credential_required) [settings/routes.py:563-564](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L563-L564) | validation | — |  |
| BR-MOD-28 | Rejected with "Explicit owner scope is required" when the scope is neither an internal job scope nor a workspace context with role owner [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18) | validation | — |  |
| BR-MOD-29 | Rejected with "Cache scope does not match execution configuration" when the scope's workspace ID differs from the config's workspace ID, or the actor differs from the config's actor user ID, or the scope's membership revision differs from the config's membership revision [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28) | validation | — |  |
| BR-MOD-30 | Rejected with "Explicit configured feature flag is required" when the multi-workspace setting is not a boolean value [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20) | validation | — |  |
| BR-MOD-31 | Rejected with "An index generation for another gateway is still running" when a ValueError is raised while creating an index generation during a search reindex request, while the state is running [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241) | validation | — |  |
| BR-MOD-32 | PickSession can change from picked to consumed. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115) | state | — |  |
| BR-MOD-33 | PickSession can change from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91) | state | — |  |
| BR-MOD-34 | The calculation applies to the use, viz, router, state and ModelTestResultRecord elements, but no calculation logic is specified. [settings/viz-router-card.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L81-L81) | calculation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-MOD-01 | `AISettingsUpdate.expected_revision (min)` [model_gateway/schemas.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L215-L215) |
| BR-MOD-02 | `VizRouterUpdate.expected_revision (min)` [settings/schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L286-L286) |
| BR-MOD-03 | `VizRouterUpdate.provider_id (max_length)` [settings/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L288-L288) |
| BR-MOD-04 | `providers (max_length)` [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195) |
| BR-MOD-05 | `PrivacySettings.reasoning_destinations (max_length)` [model_gateway/schemas.py:145-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L145-L145) |
| BR-MOD-06 | `AISettingsUpdate.request_timeout_seconds (range)`, `request_timeout_seconds (range)` [model_gateway/schemas.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L214-L214) [settings/models.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/models.py#L52-L52) |
| BR-MOD-07 | `endpoint_host_port_not_allowed` [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265) |
| BR-MOD-08 | `validate_capability_scope:guard:21-22` [model_gateway/cache.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L21-L22) |
| BR-MOD-09 | `guard:remote-embedding-not-permitted` [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229) |
| BR-MOD-10 | `guard:test_viz_router.recheck_config:706` [settings/routes.py:706-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L706-L709) |
| BR-MOD-11 | `web search endpoint or key missing` Condition: `endpoint is None or (body.provider != "searxng" and not key)` [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459) |
| BR-MOD-12 | `reindex-409-tolerated` [settings/embedding-dimensions.tsx:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L56-L56) |
| BR-MOD-13 | `guard:index-generation-unavailable` [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243) |
| BR-MOD-14 | `endpoint_host_not_parseable_ip` [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257) |
| BR-MOD-15 | `guard:discover_viz_decision_models:790` Condition: `key` [settings/routes.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L790-L791) |
| BR-MOD-16 | `normalize_query.too_long` [chat/web_search.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L108-L109) |
| BR-MOD-17 | `discover_models missing credential` [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258) |
| BR-MOD-18 | `pick.guard.poll_expired` [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112) |
| BR-MOD-19 | `normalize_query.empty` [chat/web_search.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L106-L107) |
| BR-MOD-20 | `non_success_http_status` [chat/web_search.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L326-L327) |
| BR-MOD-21 | `patch_models:unknown-or-empty-role-mapping` [settings/routes.py:321-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L321-L322) |
| BR-MOD-22 | `endpoint_scheme_host_userinfo_invalid` [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251) |
| BR-MOD-23 | `provider_allowlist_and_key` Condition: `provider not in ("tavily", "brave", "searxng", "omniroute") or not (api_key.isascii() and api_key.isprintable())` [chat/web_search.py:361-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L361-L364) |
| BR-MOD-24 | `guard:test_viz_router:682` [settings/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L682-L683) |
| BR-MOD-25 | `guard:test_viz_router:680` [settings/routes.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L680-L681) |
| BR-MOD-26 | `guard:test_viz_router:692` [settings/routes.py:692-695](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L692-L695) |
| BR-MOD-27 | `guard:_test_typesafe_router:563` [settings/routes.py:563-564](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L563-L564) |
| BR-MOD-28 | `validate_capability_scope:guard:17-18` [model_gateway/cache.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L17-L18) |
| BR-MOD-29 | `validate_capability_scope:guard:23-28` [model_gateway/cache.py:23-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L23-L28) |
| BR-MOD-30 | `validate_capability_scope:guard:19-20` [model_gateway/cache.py:19-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/cache.py#L19-L20) |
| BR-MOD-31 | `guard:index-generation-owned-by-other-gateway` [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241) |
| BR-MOD-32 | `pick.state.picked_to_consumed` [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115) |
| BR-MOD-33 | `pick.state.waiting_to_scanned` [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91) |
| BR-MOD-34 | `calc:allow_remote_visualization_routing` [settings/viz-router-card.tsx:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L81-L81) |
