# Business Rules: AI model settings and privacy

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-MODE-01 | Model must be at least 1 characters long [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) | validation | api |  |
| BR-MODE-02 | Provider id must be between 1 and 64 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89) | validation | api |  |
| BR-MODE-03 | Provider id must be between 1 and 64 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89) | validation | api |  |
| BR-MODE-04 | Requested dimensions has a value limit [model_gateway/schemas.py:245-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L245-L245) | validation | api |  |
| BR-MODE-05 | Rejected with "untestable" when a slot is present [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825) | validation | — |  |
| BR-MODE-06 | Rejected with "Configure and permit a remote embedding model first" when the authority check does not confirm that the request is permitted [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229) | validation | — |  |
| BR-MODE-07 | Rejected with "Probe denied by privacy policy" when the requested capability is embeddings or reranking and the policy does not allow embeddings (state denied) [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490) | validation | — |  |
| BR-MODE-08 | Rejected with "Probe denied by privacy policy" when the requested capability is neither embeddings nor reranking and the policy does not allow reasoning (state denied) [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492) | validation | — |  |
| BR-MODE-09 | Rejected when the error is not an API error whose status is 409 [settings/embedding-dimensions.tsx:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L56-L56) | validation | — |  |
| BR-MODE-10 | Rejected with "Index generation is not available" when no generation is provided for a search reindex request [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243) | validation | — |  |
| BR-MODE-11 | Rejected with "Configure a gateway credential first" when neither a credential nor local mode is available [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258) | validation | — |  |
| BR-MODE-12 | Rejected with "Enter the draft gateway credential to probe" when neither a credential nor local mode is available [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480) | validation | — |  |
| BR-MODE-13 | Rejected with "Test result could not be stored" when the AI model test record is missing or its state is None [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142) | validation | — |  |
| BR-MODE-14 | Rejected with "Model gateway is not configured" [model_gateway/client.py:992-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L992-L993) | validation | — |  |
| BR-MODE-15 | Rejected with "An index generation for another gateway is still running" when a value error is raised while creating the index generation, in the running state [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-MODE-01 | `model (min_length)` [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) |
| BR-MODE-02 | `provider_id (max_length)` [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89) |
| BR-MODE-03 | `provider_id (min_length)` [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89) |
| BR-MODE-04 | `requested_dimensions (range)` [model_gateway/schemas.py:245-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L245-L245) |
| BR-MODE-05 | `untestable model type` [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825) |
| BR-MODE-06 | `guard:remote-embedding-not-permitted` [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229) |
| BR-MODE-07 | `draft_probe_embeddings_denied` [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490) |
| BR-MODE-08 | `draft_probe_reasoning_denied` [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492) |
| BR-MODE-09 | `reindex-409-tolerated` [settings/embedding-dimensions.tsx:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L56-L56) |
| BR-MODE-10 | `guard:index-generation-unavailable` [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243) |
| BR-MODE-11 | `discover_models missing credential` [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258) |
| BR-MODE-12 | `draft_probe_missing_credential` [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480) |
| BR-MODE-13 | `save_test_result:row-is-none` [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142) |
| BR-MODE-14 | `discover_models_not_configured` [model_gateway/client.py:992-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L992-L993) |
| BR-MODE-15 | `guard:index-generation-owned-by-other-gateway` [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241) |
