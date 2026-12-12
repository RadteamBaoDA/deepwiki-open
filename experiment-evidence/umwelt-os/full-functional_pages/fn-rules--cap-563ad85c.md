# Business Rules: External Data Collection and News Intelligence

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-WOR-01 | Countries may contain at most 31 items [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231) | validation | api |  |
| BR-WOR-02 | Regions may contain between 1 and 32 items [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184) [timeline/_reads.py:373-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_reads.py#L373-L373) | validation | api, domain |  |
| BR-WOR-03 | Regions may contain between 1 and 32 items [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184) | validation | api |  |
| BR-WOR-04 | Requested countries may contain at most 31 items [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262) | validation | api |  |
| BR-WOR-05 | Signal count has a value limit [news/schemas.py:220-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L220-L220) | validation | api |  |
| BR-WOR-06 | Verified bot id must be at most 20 characters long [_routes/common.py:316-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L316-L316) | validation | api |  |
| BR-WOR-07 | Rejected with "Provider bearer credentials require the Authorization header" [_routes/config.py:409-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L409-L412) | validation | — |  |
| BR-WOR-08 | Rejected with "Authentication mode does not match the provider" when an expected authentication is provided and the payload authentication method differs from the expected authentication (state None) [_routes/config.py:405-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L405-L408) | validation | — |  |
| BR-WOR-09 | Rejected with "correlation scope is invalid" when the start time is not earlier than the end time, the span between them is more than 30 days, source identifiers are duplicated, regions are duplicated, or a region is invalid [news/schemas.py:200-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L200-L210) | validation | — |  |
| BR-WOR-10 | Rejected with "Header authentication is supported only for REST sources" when the payload auth method is 'http_header' and the source type is not 'api' [_routes/config.py:222-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L222-L225) | validation | — |  |
| BR-WOR-11 | Rejected with "Connector configuration revision changed; reload before validating" when the expected revision in the payload differs from the current revision [_routes/config.py:178-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L178-L182) | validation | — |  |
| BR-WOR-12 | Rejected with "Source generation changed; reload before validating" when the expected source generation in the payload differs from the source's generation [_routes/config.py:170-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L170-L173) | validation | — |  |
| BR-WOR-13 | Rejected with "Source not found" when the snapshot is missing; states are None, snapshot [_routes/config.py:113-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L113-L114) | validation | — |  |
| BR-WOR-14 | Rejected with "This source has no managed connector configuration" [_routes/config.py:115-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L115-L118) | validation | — |  |
| BR-WOR-15 | Rejected with "Correlation query is invalid" when constructing the correlation query raises a validation error [news/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L215) | validation | — |  |
| BR-WOR-16 | Rejected with "correlation time bounds must be timezone-aware" when the value has no timezone information or no UTC offset [news/schemas.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L193-L194) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-WOR-01 | `countries (max_length)` [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231) |
| BR-WOR-02 | `regions (max_length)` [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184) [timeline/_reads.py:373-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_reads.py#L373-L373) |
| BR-WOR-03 | `regions (min_length)` [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184) |
| BR-WOR-04 | `CiiUnavailableRead.requested_countries (max_length)` [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262) |
| BR-WOR-05 | `signal_count (range)` [news/schemas.py:220-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L220-L220) |
| BR-WOR-06 | `verified_bot_id (max_length)` [_routes/common.py:316-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L316-L316) |
| BR-WOR-07 | `Authorization header required for bearer credentials` [_routes/config.py:409-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L409-L412) |
| BR-WOR-08 | `auth mode does not match provider` [_routes/config.py:405-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L405-L408) |
| BR-WOR-09 | `CorrelationQuery.validate_scope.guard` [news/schemas.py:200-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L200-L210) |
| BR-WOR-10 | `header auth only for REST` [_routes/config.py:222-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L222-L225) |
| BR-WOR-11 | `revision mismatch` [_routes/config.py:178-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L178-L182) |
| BR-WOR-12 | `source generation mismatch` [_routes/config.py:170-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L170-L173) |
| BR-WOR-13 | `snapshot not found` [_routes/config.py:113-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L113-L114) |
| BR-WOR-14 | `unsupported source type` [_routes/config.py:115-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L115-L118) |
| BR-WOR-15 | `correlation query invalid` [news/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L215) |
| BR-WOR-16 | `CorrelationQuery.aware_utc.guard` [news/schemas.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L193-L194) |
