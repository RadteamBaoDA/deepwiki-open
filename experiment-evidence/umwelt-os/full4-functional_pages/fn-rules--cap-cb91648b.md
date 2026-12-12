# Business Rules: AI Settings, Integrations and Privacy Configuration

## Rules

| Class | Rules |
|---|---|
| validation | 26 |
| calculation | 2 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-SET-01 | Open router browse limit must be at least 1 [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345) | validation | api |  |
| BR-SET-02 | Prompts must be at least 1 characters long [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157) | validation | api |  |
| BR-SET-03 | Providers may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195) | validation | api |  |
| BR-SET-04 | Role must match the required format [model_gateway/routes.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L561-L561) | validation | api |  |
| BR-SET-05 | Total count has a value limit [settings/openrouter_models.py:223-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py#L223-L223) | validation | domain |  |
| BR-SET-06 | Rejected with "provider id and model must be provided together" when exactly one of the provider ID and the model is missing [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371) [chat/schemas.py:816-817](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L816-L817) | validation | — |  |
| BR-SET-07 | Rejected when the reduced-dimension embedding probe fails to prove the embeddings capability or returns an embedding whose length differs from the index dimension limit (only when `native &gt; _MAX_INDEX_DIMENSIONS`) [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347) | validation | — |  |
| BR-SET-08 | Rejected with "Probe denied by privacy policy" when the probe is for embeddings or reranking, the privacy policy does not allow embeddings, and the destination is not a local provider [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586) | validation | — |  |
| BR-SET-09 | Rejected with "Probe denied by privacy policy" when the probe is not for embeddings or reranking, the privacy policy does not allow reasoning, and the destination is not a local provider [model_gateway/routes.py:587-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L587-L592) | validation | — |  |
| BR-SET-10 | Rejected with "Requested dimensions apply to embeddings only" when a requested dimension count is provided and the capability is not embeddings [model_gateway/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L259-L260) | validation | — |  |
| BR-SET-11 | Rejected when the gateway base URL is missing (code network_denied) [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867) | validation | — |  |
| BR-SET-12 | Rejected when the endpoint is missing, or the provider is not searxng and no key is supplied (code credential_required) [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459) | validation | — |  |
| BR-SET-13 | Rejected with "Model is not configured on this provider" when the chosen model is not configured on the provider (only when `body.provider_id is not None and body.model is not None`) [model_gateway/routes.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L393-L394) | validation | — |  |
| BR-SET-14 | Rejected with "Only chat (llm) models can be probed for chat" when the configured model's type is not "llm" (only when `body.provider_id is not None and body.model is not None`) [model_gateway/routes.py:395-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L395-L398) | validation | — |  |
| BR-SET-15 | Rejected when the embedding model returns a different number of dimensions than requested (only when `mapping.requested_dimensions is not None`) [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325) | validation | — |  |
| BR-SET-16 | Rejected when the web search response body is larger than the allowed maximum response size (code provider_error) [chat/web_search.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L336-L337) | validation | — |  |
| BR-SET-17 | Rejected when the normalized web search query is longer than the allowed maximum number of characters (code query_too_long) [chat/web_search.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L108-L109) | validation | — |  |
| BR-SET-18 | Rejected with "Configure this model role first" when no model mapping is configured for the requested role [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577) | validation | — |  |
| BR-SET-19 | Rejected when the response media type is not JSON (code provider_error) [chat/web_search.py:329-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L329-L332) | validation | — |  |
| BR-SET-20 | Rejected when the price value is not text or is longer than 32 characters [settings/openrouter_models.py:152-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py#L152-L153) | validation | — |  |
| BR-SET-21 | Rejected when no API key is available (code credential_required) [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864) [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512) | validation | — |  |
| BR-SET-22 | Rejected with "Probe denied by current settings" when the current privacy settings do not allow the probe for the requested capability to the destination (or 'remote' when none is set) given the role and mapping [model_gateway/routes.py:609-617](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L609-L617) | validation | — |  |
| BR-SET-23 | Rejected when the normalized query is empty (code empty_query) [chat/web_search.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L106-L107) | validation | — |  |
| BR-SET-24 | Rejected when the provider response is not successful [chat/web_search.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L326-L327) | validation | — |  |
| BR-SET-25 | Rejected when the provider is not one of tavily, brave, searxng or omniroute, or the API key contains characters that are not printable ASCII [chat/web_search.py:361-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L361-L364) | validation | — |  |
| BR-SET-26 | Rejected with "Provider model probes support the chat role only" when the role being tested is not "chat" (only when `body.provider_id is not None and body.model is not None`) [model_gateway/routes.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L387-L390) | validation | — |  |
| BR-SET-27 | Local is the membership of kind in LOCAL_PROVIDER_KINDS when kind is provided, otherwise the bool of stored combined with stored.local. [_settings/common.py:419-419](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L419-L419) [model_gateway/routes.py:580-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L580-L580) | calculation | — |  |
| BR-SET-28 | Options is the sorted set of standard dimensions below the default plus the default when reducible, otherwise only the default. [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363) | calculation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-SET-01 | `OpenRouterBrowseRequest.limit (min)` [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345) |
| BR-SET-02 | `prompts (min_length)` [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157) |
| BR-SET-03 | `providers (max_length)` [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195) |
| BR-SET-04 | `role (pattern)` [model_gateway/routes.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L561-L561) |
| BR-SET-05 | `total_count (range)` [settings/openrouter_models.py:223-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py#L223-L223) |
| BR-SET-06 | `ProbeRequest._both_or_neither`, `message_mutation_override_pair`, `send_message_override_pair` [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371) [chat/schemas.py:816-817](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L816-L817) [chat/schemas.py:790-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L790-L791) |
| BR-SET-07 | `embedding_reduction_probe_failed` [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347) |
| BR-SET-08 | `embeddings/reranking privacy denial` [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586) |
| BR-SET-09 | `reasoning privacy denial` [model_gateway/routes.py:587-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L587-L592) |
| BR-SET-10 | `_draft_mapping:dimensions-embeddings-only` [model_gateway/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L259-L260) |
| BR-SET-11 | `guard:network_denied` [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867) |
| BR-SET-12 | `web search endpoint or key missing` [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459) |
| BR-SET-13 | `probe_model_not_configured` [model_gateway/routes.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L393-L394) |
| BR-SET-14 | `probe_model_not_llm` [model_gateway/routes.py:395-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L395-L398) |
| BR-SET-15 | `embedding_dimensions_mismatch_requested` [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325) |
| BR-SET-16 | `guard:modules/chat/web_search.py:336` [chat/web_search.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L336-L337) |
| BR-SET-17 | `normalize_query.too_long` [chat/web_search.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L108-L109) |
| BR-SET-18 | `mapping is None` [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577) |
| BR-SET-19 | `guard:modules/chat/web_search.py:329` [chat/web_search.py:329-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L329-L332) |
| BR-SET-20 | `price.invalid_type_or_length` [settings/openrouter_models.py:152-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py#L152-L153) |
| BR-SET-21 | `guard:credential_required`, `n8n key missing` [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864) [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512) |
| BR-SET-22 | `may_send denial` [model_gateway/routes.py:609-617](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L609-L617) |
| BR-SET-23 | `normalize_query.empty` [chat/web_search.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L106-L107) |
| BR-SET-24 | `non_success_http_status` [chat/web_search.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L326-L327) |
| BR-SET-25 | `provider_allowlist_and_key` [chat/web_search.py:361-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L361-L364) |
| BR-SET-26 | `probe_chat_role_only` [model_gateway/routes.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L387-L390) |
| BR-SET-27 | `calc:resolve_draft_provider:419`, `local` [_settings/common.py:419-419](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L419-L419) [model_gateway/routes.py:580-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L580-L580) |
| BR-SET-28 | `embedding_dimension_options` [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363) |
