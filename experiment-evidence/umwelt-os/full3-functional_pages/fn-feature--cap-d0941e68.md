# Personal Data Collection, Search and Chat Workspace

## What It Is For

- **Collection:** It receives provider webhooks and runs collections on a schedule or on demand through connector endpoints and jobs. - **Capacity control:** Each collection attempt must first be admitted through a bounded, fenced network-capacity slot before any outbound call is made. [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) - **Processing notices:** The system receives a notice when a news document is ready for use. [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) - **Search upkeep:** The system receives search-build requests that keep the search index current. [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) - **Search access:** An external client can read search index entries only for a workspace it is authorized to access. [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) - **Knowledge changes:** An external client can retrieve recent changes to knowledge items through a changes feed. [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) - **Timeline access:** An external client can retrieve a timeline only after its input has been validated. [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) - **Sign-in sessions:** An external client can list its current sign-in sessions after its terms version has been checked. [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) - **Generated interface content:** Generated interface frames are served to an external client only after its input and public origin checks pass. [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) - **Metrics access:** Service metrics are available to an external client only when it presents the correct bearer token. [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) - **Query limits:** A result limit must be between 1 and 100, and query text may not exceed 1024 characters. [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190) - **Sync resets:** A sync reset must specify an expected connector revision of at least 1 and an expected source generation of at least 1. [_routes/common.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L104-L104) [_routes/common.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L103-L103) - **Identifier formats:** Coin identifiers and policy gateway identities must match their required formats. [connectors/coin_catalog.py:47-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/coin_catalog.py#L47-L48) [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) The records provided do not describe chat conversations, goal and task planning, dashboards, or daily briefs in detail, so those areas cannot be fully described from this source. [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572)

## Who Uses It

- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-OTH-12 | Consume chat response messages | command | Message producer [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) |
| UC-OTH-13 | news.document.ready | command | Message producer [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) |
| UC-OTH-27 | Consume workspace real-time messages | command | Message producer [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119) |
| UC-OTH-14 | arq:search-build | command | Message producer [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) |
| UC-OTH-10 | GET /agent-reads/{job_id}/status | command | External client [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775) |
| UC-OTH-21 | List sign-in sessions for an external client | command | External client [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| UC-OTH-11 | GET /api/v1/knowledge/changes | command | External client [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) |
| UC-OTH-19 | Search workspace index items | command | External client [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) |
| UC-OTH-22 | Retrieve the timeline for an external client | command | External client [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) |
| UC-OTH-02 | Serve generated UI frame to external client | command | External client [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) |
| UC-OTH-18 | GET /github/webhook-status | command | External client [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) |
| UC-OTH-03 | Retrieve service metrics for an external client | command | External client [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) |
| UC-OTH-29 | [Search CoinGecko coins for an external client](fn-uc--UC-OTH-29) | command | External client [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| UC-OTH-24 | POST /github/oauth/callback/{source_id}/github/sync/reset | command | External client [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |
| UC-OTH-23 | [Receive GitHub webhook deliveries](fn-uc--UC-OTH-23) | command | External client [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
| UC-OTH-16 | [Dispatch scheduled connector collection requests](fn-uc--UC-OTH-16) | command | Timer [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |
| UC-OTH-28 | [Refresh hourly maintenance summary](fn-uc--UC-OTH-28) | command | Timer [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| UC-OTH-20 | Run scheduled collection job | command | Timer [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11) |
| UC-OTH-25 | Revoke GitHub grant | command | Any authenticated user [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) |
| UC-OTH-17 | Get local weather | command | Any authenticated user [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) |
| UC-OTH-07 | [drive snapshot phase](fn-uc--UC-OTH-07) | command | Any authenticated user [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |
| UC-OTH-15 | Decide an action | command | Any authenticated user [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) |
| UC-OTH-09 | [Run a Telegram call](fn-uc--UC-OTH-09) | command | Any authenticated user [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
| UC-OTH-04 | Create a collected item | command | Any authenticated user [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101) |
| UC-OTH-06 | Handle browser control callback | command | Any authenticated user [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |
| UC-OTH-08 | Trigger a packaged collection wake | command | Any authenticated user [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53) |
| UC-OTH-05 | Choose a phone option | command | Any authenticated user [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) |
| UC-OTH-01 | Keep the assistant theme banner choice | command | Any authenticated user [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) |
| UC-OTH-26 | Test connection | command | Any authenticated user [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) |
| UC-OTH-30 | Upload documents | command | Any authenticated user [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) |
| UC-OTH-34 | Retry | query | Any authenticated user [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98) |
| UC-OTH-35 | lookup | query | Any authenticated user [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173) |
| UC-OTH-32 | get conversation approvals | query | Any authenticated user [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) |
| UC-OTH-33 | get metric catalog | query | Any authenticated user [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567) |
| UC-OTH-43 | open event stream | query | Any authenticated user [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761) |
| UC-OTH-44 | build google books request | query | Any authenticated user [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211) |
| UC-OTH-38 | drive fetch changes page | query | Any authenticated user [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) |
| UC-OTH-42 | tmdb url | query | Any authenticated user [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) |
| UC-OTH-45 | usgs request | query | Any authenticated user [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30) |
| UC-OTH-36 | expand folder children | query | Any authenticated user [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077) |
| UC-OTH-46 | test keyed transport pins and does not log key | query | Any authenticated user [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389) |
| UC-OTH-31 | list models | query | Any authenticated user [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622) |
| UC-OTH-37 | get page | query | Any authenticated user [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127) |
| UC-OTH-41 | collect world data | query | Any authenticated user [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489) |
| UC-OTH-47 | build mal request | query | Any authenticated user [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82) |
| UC-OTH-39 | youtube fetch | query | Any authenticated user [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217) |
| UC-OTH-40 | collect fhir observations | query | Any authenticated user [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382) |

### UC-OTH-12: Consume chat response messages

#### Summary

- Id: UC-OTH-12 [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)
- Goal: The system receives a message on chat:response:&lt;response_id&gt;. [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)
- Actors: Message producer [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)
- Trigger: chat:response:&lt;response_id&gt; [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)
- Confidence: confirmed [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)

#### Main Flow

1. The message producer receives the chat response message and processes it as a consumer. [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-13: news.document.ready

#### Summary

- Id: UC-OTH-13 [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)
- Goal: The system receives a message on news.document.ready. [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)
- Actors: Message producer [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)
- Trigger: news.document.ready [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)
- Confidence: confirmed [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)

#### Main Flow

1. The system receives a message on news.document.ready. [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-27: Consume workspace real-time messages

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-27 [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)
- Goal: Deliver workspace real-time updates to the message producer so that connected workspace views stay current. [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)
- Actors: Message producer [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)
- Trigger: realtime:workspace:* [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)
- Confidence: inferred [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)

#### Main Flow

1. The message producer receives each workspace real-time update as it is published. [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-14: arq:search-build

#### Summary

- Id: UC-OTH-14 [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)
- Goal: The system receives a message on arq:search-build. [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)
- Actors: Message producer [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)
- Trigger: arq:search-build [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)
- Confidence: confirmed [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)

#### Main Flow

1. The system receives a message on arq:search-build. [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-10: GET /agent-reads/{job_id}/status

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-10 [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
- Goal: The system checks a condition that the request must meet. [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
- Actors: External client [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
- Trigger: GET /agent-reads/{job_id}/status [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
- Confidence: inferred [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)

#### Main Flow

1. External client calls GET /agent-reads/{job_id}/status. [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)
2. The system validates the request. [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65) [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)
3. The system checks a condition that the request must meet. [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)

#### Business Rules

- BR-GEN-292: Agent cancel job token must match the required format [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65)
- BR-GEN-293: Agent job token must match the required format [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
- BR-GEN-3235: Rejected (condition: ) [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-369: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-372: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-432: Agent origin must be at least 9 characters long [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51)
- BR-GEN-619: Agent target url must be at most 2048 characters long [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50)
- BR-GEN-632: Agent timeout seconds has a value limit [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54)
- BR-GEN-67: Agent claim generation must be at least 1 [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775)



### UC-OTH-21: List sign-in sessions for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-21 [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
- Goal: An external client retrieves its current sign-in sessions after its terms version is checked. [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
- Actors: External client [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
- Trigger: GET /api/v1/auth/sessions [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
- Confidence: inferred [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)

#### Preconditions

- Requires account. [auth/routes.py:1210-1210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1210-L1210)

#### Main Flow

1. The external client requests its sign-in sessions. [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)
2. The system checks that the terms version matches the required format. [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)

#### Business Rules

- BR-AUT-188: The condition of this rule could not be worded in business terms. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-CONN-70: The condition of this rule could not be worded in business terms. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-3601: The condition of this rule could not be worded in business terms. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-626: Row terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GOA-04: Row citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-OWN-150: The condition of this rule could not be worded in business terms. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-349: The condition of this rule could not be worded in business terms. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)



### UC-OTH-11: GET /api/v1/knowledge/changes

#### Summary

- Id: UC-OTH-11 [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)
- Goal: External client calls GET /api/v1/knowledge/changes. [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)
- Actors: External client [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)
- Trigger: GET /api/v1/knowledge/changes [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)
- Confidence: confirmed [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)

#### Preconditions

- Requires workspace read. [temporal/routes.py:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L168-L168)

#### Main Flow

1. External client calls GET /api/v1/knowledge/changes. [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)

#### Business Rules

- BR-OTH-01: must pass its query ge 1 le 100 check [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190)
- BR-OTH-02: must pass its query max length 1024 check [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-19: Search workspace index items

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-19 [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
- Goal: An external client can read the search index entries for a workspace it is authorized to access. [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
- Actors: External client [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
- Trigger: GET /api/v1/search/index [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
- Confidence: inferred [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)

#### Preconditions

- Requires workspace observer read. [search/routes.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L202-L202)

#### Main Flow

1. An external client requests the workspace search index. [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)
2. The system checks that a valid workspace ID is provided. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
4. The system validates the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
5. The system checks that the search mapping is configured. [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
6. The system reads the search index items for the workspace. [search/public.py:1326-1328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1326-L1328)

#### Alternative and Exception Flows

- Internal checks: BR-GEN-1087, BR-GEN-1564, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-828, BR-GEN-924, BR-OTH-116, BR-OTH-132, BR-OTH-181 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199)



### UC-OTH-22: Retrieve the timeline for an external client

#### Summary

- Id: UC-OTH-22 [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
- Goal: Let an external client retrieve the timeline after its input is validated. [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
- Actors: External client [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
- Trigger: GET /api/v1/timeline [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
- Confidence: confirmed [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)

#### Preconditions

- Requires workspace observer read. [timeline/routes.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L98-L98)

#### Main Flow

1. The external client sends a request to retrieve the timeline. [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)
2. The system validates that the precision matches the required format. [timeline/routes.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L107-L107)

#### Business Rules

- BR-OTH-28: Precision must match the required format [timeline/routes.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L107-L107)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96)



### UC-OTH-02: Serve generated UI frame to external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-02 [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
- Goal: Let an external client receive the generated UI frame only after its input and public origin checks pass. [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
- Actors: External client [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
- Trigger: GET /genui-frame [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
- Confidence: inferred [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)

#### Main Flow

1. The external client requests the generated UI frame. [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)
2. The system checks that the milestone value is at most 500 characters long. [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
3. The system parses the configured public origin setting and accepts it only when it is a valid http or https origin; a missing or invalid value yields no origin. [core/public-origin.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L12-L12)
4. When no public origin is configured, the system checks the forwarded protocol and host, accepting them only when the protocol is http or https and the host is valid. [core/public-origin.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L39-L39)

#### Business Rules

- BR-GOA-28: New milestone must be at most 500 characters long [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
- BR-OTH-45: Rejected when the raw origin value is missing [core/public-origin.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L12-L12) [core/guarded-navigation.tsx:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/guarded-navigation.tsx#L213-L213)
- BR-OTH-49: Rejected when the forwarded protocol is neither http nor https, or the forwarded host is missing or fails the host pattern check [core/public-origin.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/public-origin.ts#L39-L39)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19)



### UC-OTH-18: GET /github/webhook-status

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-18 [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
- Goal: The system checks a condition that the request must meet. [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
- Actors: External client [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
- Trigger: GET /github/webhook-status [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
- Confidence: inferred [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)

#### Main Flow

1. External client calls GET /github/webhook-status. [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)
2. The request identifier is checked against the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks whether the webhook capacity record is available. [_routes/delivery.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L123-L124)
4. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
5. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Alternative and Exception Flows

- Internal checks: BR-OWN-105, BR-OWN-61 [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Business Rules

- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3235: Rejected (condition: ) [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115)



### UC-OTH-03: Retrieve service metrics for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-03 [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
- Goal: Give an external client access to service metrics only when it presents the correct bearer token. [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
- Actors: External client [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
- Trigger: GET /metrics [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
- Confidence: inferred [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)

#### Main Flow

1. The external client requests the service metrics. [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)
2. The system checks that the request carries the correct bearer token for the metrics access credential. [core/metrics_http.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L66-L66)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "unauthorized". [core/metrics_http.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L66-L66)

#### Business Rules

- BR-OTH-63: Rejected with "unauthorized" when a token is present [core/metrics_http.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L66-L66)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98)



### UC-OTH-24: POST /github/oauth/callback/{source_id}/github/sync/reset

#### Summary

- Id: UC-OTH-24 [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
- Goal: The system validates the request. [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
- Actors: External client [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
- Trigger: POST /github/oauth/callback/{source_id}/github/sync/reset [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
- Confidence: confirmed [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)

#### Main Flow

1. External client calls POST /github/oauth/callback/{source_id}/github/sync/reset. [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)
2. The system checks that the expected source generation and expected connector revision are each at least 1 and that the expected scope digest matches the required format. [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
3. The system checks the reset request. [_routes/common.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L104-L104) [_routes/common.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L105-L105)

#### Alternative and Exception Flows

- If Reset sync expected scope sha 256 is invalid, the system shows "GitHub scope review is invalid". [_routes/common.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L105-L105) [service/github_binding.py:912-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_binding.py#L912-L913)

#### Business Rules

- BR-OTH-05: Reset sync expected connector revision must be at least 1 [_routes/common.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L104-L104)
- BR-OTH-06: GitHub scope review is invalid [_routes/common.py:105-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L105-L105) [service/github_binding.py:912-913](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_binding.py#L912-L913)
- BR-OTH-07: Reset sync expected source generation must be at least 1 [_routes/common.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L103-L103)
- BR-REP-14: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349)



### UC-OTH-20: Run scheduled collection job

#### Summary

- Id: UC-OTH-20 [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)
- Goal: Start the scheduled collection job from its timer so that collections run without manual action. [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)
- Actors: Timer [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)
- Trigger: 17 3 * * * [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)
- Confidence: confirmed [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)

#### Main Flow

1. The Timer starts the job on the schedule 17 3 * * *. [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-25: Revoke GitHub grant

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-25 [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
- Goal: Let an authenticated user revoke a GitHub grant so that the access it gives is removed. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
- Actors: Any authenticated user [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
- Trigger: Any authenticated user starts "Revoke GitHub grant" on Revoke github grant [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
- Confidence: inferred [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)

#### Main Flow

1. Any authenticated user starts the revoke GitHub grant action from the Revoke github grant screen. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
2. The system calls DELETE /applications/{client_id}/grant. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)
3. The system checks that the request does not break this rule: GitHub grant revocation was not confirmed. [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "GitHub grant revocation was not confirmed". [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193)

#### Postconditions

- The system calls DELETE /applications/{client_id}/grant. [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)

#### Business Rules

- BR-GEN-2702: Rejected with "GitHub grant revocation was not confirmed" when the response status is anything other than 204 [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193)

#### Screens

- Revoke github grant [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183)



### UC-OTH-17: Get local weather

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-17 [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
- Goal: Give the user their current local weather when the weather data is available and valid. [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
- Actors: Any authenticated user [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
- Trigger: Any authenticated user chooses "Show local weather" on Local weather route [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
- Confidence: inferred [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

> Note: flow may be incomplete [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:732-732](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L732-L732)

#### Main Flow

1. Any authenticated user chooses Show local weather on the local weather route. [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports a failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system calculates the coordinates, key and unit for the weather request. [dashboard/local_weather.py:192-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L192-L192) [dashboard/weather-model.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/weather-model.ts#L58-L58)
6. The local weather record is moved to granted and hidden. [dashboard/local-weather.tsx:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L44-L44) [dashboard/local-weather.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L46-L46)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the request is rejected (local weather unavailable). [dashboard/local_weather.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L63-L64)
- If the condition is not met, the request is rejected (local weather unavailable). [dashboard/local_weather.py:126-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L126-L127)

#### Postconditions

- The local weather record is moved to granted and hidden. [dashboard/local-weather.tsx:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L44-L44) [dashboard/local-weather.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L46-L46)

#### Business Rules

- BR-OTH-12: Lat has a value limit [dashboard/routes.py:734-734](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L734-L734)
- BR-OTH-13: Locale must match the required format [dashboard/routes.py:736-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L736-L736)
- BR-OTH-136: Rejected when the current weather data is not a dictionary (code local_weather_unavailable) [dashboard/local_weather.py:126-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L126-L127)
- BR-OTH-16: Lon has a value limit [dashboard/routes.py:735-735](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L735-L735)
- BR-OTH-190: Rejected when the response is a redirect, has a status of 400 or higher, or its body exceeds the maximum allowed size (code local_weather_unavailable) [dashboard/local_weather.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L63-L64)
- BR-OTH-235: test missing extras are none can change from any state to granted. [dashboard/local-weather.tsx:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L44-L44)
- BR-OTH-236: test missing extras are none can change from any state to hidden. [dashboard/local-weather.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L46-L46)
- BR-OTH-243: No calculation details are supplied for this rule. [dashboard/local-weather.tsx:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/local-weather.tsx#L22-L22)
- BR-OTH-244: No calculation content is provided for this rule, which applies to get local weather. [dashboard/local_weather.py:192-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/local_weather.py#L192-L192)
- BR-OTH-249: This calculation rule applies to getting local weather. [dashboard/weather-model.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/weather-model.ts#L58-L58)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Local weather route [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)

#### Open Questions

- flow may be incomplete [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-15: Decide an action

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-15 [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Goal: An authenticated user decides an action on the Action row and receives the result for the current workspace. [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Actors: Any authenticated user [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Trigger: Any authenticated user starts "Decide an action" on Action row [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
- Confidence: inferred [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:625-625](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L625-L625) [automations/routes.py:626-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L626-L626)

#### Main Flow

1. Any authenticated user starts the decide action on the Action row. [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful before it returns the body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OTH-24: Ordinal must be between 1 and 10 [automations/routes.py:621-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L621-L621)
- BR-OTH-25: Ordinal must be between 1 and 10 [automations/routes.py:621-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L621-L621)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Action row [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218)



### UC-OTH-04: Create a collected item

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-04 [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
- Goal: Let any signed-in user create a new item that is enriched with external embedding and reranking results. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
- Actors: Any authenticated user [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
- Trigger: Any authenticated user starts "Create a collected item" on the screen [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
- Confidence: inferred [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)

#### Main Flow

1. Any authenticated user starts the create action. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)
2. The system calls the external embedding and reranking services to process the new item. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)

#### Postconditions

- The system calls the external embedding and reranking services to process the new item. [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101)



### UC-OTH-06: Handle browser control callback

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-06 [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- Goal: Allow any authenticated user to trigger a browser control callback and record its job event with the external system. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- Actors: Any authenticated user [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- Trigger: Any authenticated user starts "Handle browser control callback" on Fetch static target permit [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- Confidence: inferred [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Main Flow

1. Any authenticated user starts the browser control callback. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
2. The system checks the incoming callback request. [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
3. The system sends the job event for the requested job to the external system. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Postconditions

- The system sends the job event for the requested job to the external system. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Business Rules

- BR-GEN-293: Agent job token must match the required format [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
- BR-GEN-369: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-372: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-432: Agent origin must be at least 9 characters long [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51)
- BR-GEN-619: Agent target url must be at most 2048 characters long [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50)
- BR-GEN-632: Agent timeout seconds has a value limit [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54)
- BR-GEN-67: Agent claim generation must be at least 1 [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)

#### Screens

- Fetch static target permit [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)



### UC-OTH-08: Trigger a packaged collection wake

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-08 [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
- Goal: The system calls POST /webhook/{webhook_path}. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
- Actors: Any authenticated user [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
- Trigger: Any authenticated user starts "Trigger a packaged collection wake" on Wake packaged collection [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
- Confidence: inferred [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Main Flow

1. Any authenticated user starts the post wake action on the Wake packaged collection screen. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)
2. The system sends a webhook request to the packaged collection's webhook address. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Postconditions

- The system sends a webhook request to the packaged collection's webhook address. [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Screens

- Wake packaged collection [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53)



### UC-OTH-05: Choose a phone option

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-05 [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
- Goal: Let any authenticated user pick one offered option from the phone screen and record that choice once. [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
- Actors: Any authenticated user [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
- Trigger: Any authenticated user starts "Choose a phone option" on Pick phone [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
- Confidence: inferred [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)

#### Preconditions

- PickSession state is one of: scanned. [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)

#### Main Flow

1. Any authenticated user starts the choose action on the Pick phone screen. [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks the response and continues only when it is valid. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. PickSession changes from scanned to picked. [pick/public.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L102-L102)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L100-L101)
- Internal checks: BR-GEN-2059, BR-GEN-2369, BR-GEN-2671, BR-OWN-105, BR-OWN-61 [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64) [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)

#### Postconditions

- PickSession changes from scanned to picked. [pick/public.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L102-L102)

#### Business Rules

- BR-GEN-2059: Rejected when the session is missing, its state is not the expected state, or its expiry time is at or before the current time [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)
- BR-GEN-2369: Rejected when the session ID does not fully match the required 128-bit URL-safe token format [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- BR-GEN-2671: Rejected when the time remaining before the deadline is zero or less [connectors/native_fetch.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L183-L184) [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- BR-OTH-140: The condition of this rule could not be worded in business terms. [pick/public.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L100-L101)
- BR-OTH-237: PickSession can change from scanned to picked. [pick/public.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L102-L102)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Pick phone [pick/pick-phone.tsx:26-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L26-L95)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79)



### UC-OTH-01: Keep the assistant theme banner choice

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-01 [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
- Goal: Let an authenticated user keep the assistant theme banner choice only after the system confirms the workspace, session, and request are still valid. [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
- Actors: Any authenticated user [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
- Trigger: Any authenticated user chooses "Keep" on Assistant theme banner [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
- Confidence: inferred [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)

#### Preconditions

- Requires account write. [settings/routes.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L86-L86)
- The action is enabled only when: !(saving \|\| !confirmedPreferences). [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)

#### Main Flow

1. The authenticated user chooses Keep on the assistant theme banner. [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response indicates success before returning the body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request by rejecting control characters or names over 80 characters, requiring a valid IANA timezone, and requiring a session digest. [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Business Rules

- BR-GEN-143: Reject control characters or names over 80 characters [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)
- BR-GEN-179: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-635: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-637: Time zone must be at least 1 characters long [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GOA-42: Source time zone must be at most 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-OWN-07: Your name (optional) must be at most 200 characters long [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Assistant theme banner [chat/assistant-theme-banner.tsx:78-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L78-L95)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90)



### UC-OTH-26: Test connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-26 [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
- Goal: Let an authenticated user check whether a selected connector responds correctly to a REST sample request. [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
- Actors: Any authenticated user [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
- Trigger: Any authenticated user chooses "Test connection" on Rest test [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
- Confidence: inferred [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)

#### Main Flow

1. Any authenticated user chooses Test connection on the REST test screen. [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)
2. The system sends a REST sample request to the selected connector. [sources/rest-sample.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample.ts#L12-L12)
3. The system checks whether the workspace is still current after reading the connector's response. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response was successful and then returns the result or reports the failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- Internal checks: BR-OWN-105, BR-OWN-61 [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Postconditions

- The system sends a REST sample request to the selected connector. [sources/rest-sample.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample.ts#L12-L12)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Rest test [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48)



### UC-OTH-30: Upload documents

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-30 [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
- Goal: Get a user's chosen file uploaded into the workspace so that processing can begin. [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
- Actors: Any authenticated user [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
- Trigger: Any authenticated user chooses "Upload" on Upload [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
- Confidence: inferred [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)

#### Main Flow

1. The user chooses Upload on the Upload screen. [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)
2. The system submits the selected file to the finance import or standard document upload service. [ingestion/upload.tsx:178-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L178-L179)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response indicates success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the request fails, the system shows "Upload failed.". [ingestion/upload.tsx:182-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L182-L182)

#### Postconditions

- The system submits the selected file to the finance import or standard document upload service. [ingestion/upload.tsx:178-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L178-L179)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98)



### UC-OTH-34: Retry

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-34 [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
- Goal: not stated [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
- Actors: Any authenticated user [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
- Trigger: Any authenticated user chooses "Retry" on Global settings content [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
- Confidence: inferred [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)

#### Preconditions

- Requires owner. [system/routes.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L35-L35) [connectors/routes.py:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L85-L85)

#### Main Flow

1. Any authenticated user opens Global settings content and chooses "Retry". [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)
2. The system checks that the request does not break this rule: globalSettings.accessDenied. [global/page.tsx:75-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L75-L80)
3. The system checks that the request does not break this rule: Workspace context is unavailable. [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
4. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
5. The system calls GET /api/v1/operator/live-map/terms-review. [global/page.tsx:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L72-L72)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "globalSettings.accessDenied". [global/page.tsx:75-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L75-L80)
- If the condition is not met, the system shows "Workspace context is unavailable". [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the request fails, the system shows "Could not load global settings. Reload and try again.". [global/page.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L87-L87)

#### Business Rules

- BR-OTH-213: Rejected with "globalSettings.accessDenied" (condition: session.isInstanceAdmin) [global/page.tsx:75-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L75-L80) [global/page.tsx:146-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L146-L151)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-124: Rejected with "Workspace context is unavailable" when the workspace context is unavailable [core/workspace-context.tsx:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/workspace-context.tsx#L33-L33)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Global settings content [global/page.tsx:53-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L53-L140)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98)



### UC-OTH-35: lookup

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-35 [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
- Goal: not stated [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
- Actors: Any authenticated user [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
- Trigger: Any authenticated user starts "lookup" on Trip images handler run [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
- Confidence: inferred [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)

#### Main Flow

1. Any authenticated user starts "lookup" on Trip images handler run. [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
2. The system calls GET https://en.wikipedia.org/api/rest_v1/page/summary/. [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163)
3. The system recalculates where.rating gte. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
4. The system checks that the request does not break this rule: host_denied. [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)
5. The system checks that the request does not break this rule: not_commons. [chat/media.py:141-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L141-L146)
6. The system calls GET https://commons.wikimedia.org/w/api.php. [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)
7. The system checks that the request does not break this rule: license_rejected. [chat/media.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L182-L183)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (media error). [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)
- If the condition is not met, the request is rejected (media error). [chat/media.py:141-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L141-L146)
- If the condition is not met, the request is rejected (media error). [chat/media.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L182-L183)
- Internal checks: BR-GEN-1257, BR-GEN-1639, BR-GEN-1913, BR-GEN-2353, BR-OTH-114, BR-OTH-157 [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)

#### Business Rules

- BR-GEN-1257: Rejected when the declared content length consists only of digits and exceeds the size limit (code too_large) [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- BR-GEN-1639: Rejected when the accumulated media response body is greater than the allowed size limit (code too_large) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- BR-GEN-1913: Rejected when the Hardcover mode is neither catalog nor upcoming (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2353: The condition of this rule could not be worded in business terms. (code upstream_rejected) [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- BR-GEN-3650: Media proxy and tile retrieval, crawling agent reads for an instance, creating messages, lookups and listing models are covered by this calculation. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-689: Web citation url must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)
- BR-OTH-114: Rejected when the URL is longer than 2048 characters, does not use the https scheme, has no host, has an IP address as its host, has a colon in its host, has no dot in its host, is localhost, ends with .localhost, .local or .internal, carries a username or password, uses a port other than 443, has a fragment, or contains control characters (code host_denied) [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120)
- BR-OTH-150: The condition of this rule could not be worded in business terms. (code license_rejected) [chat/media.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L182-L183)
- BR-OTH-157: Rejected when the secret is empty (code not_configured) [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60)
- BR-OTH-176: Rejected when the URL host is not upload.wikimedia.org, its path has fewer than five segments, or its first two path segments are not wikipedia and commons (code not_commons) [chat/media.py:141-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L141-L146)
- BR-OTH-178: Rejected when the URL scheme is not https, it has no host, its host is neither an allowed proxy host nor a matching search thumbnail host, it includes a username or password, its port is present and not 443, it has a fragment, or it contains control characters (code host_denied) [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)

#### Screens

- Trip images handler run [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173)



### UC-OTH-32: get conversation approvals

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-32 [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
- Goal: not stated [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
- Actors: Any authenticated user [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
- Trigger: Any authenticated user starts "get conversation approvals" on Conversation agent activity [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
- Confidence: inferred [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)

#### Main Flow

1. Any authenticated user starts "get conversation approvals" on Conversation agent activity. [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Business Rules

- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Conversation agent activity [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116)



### UC-OTH-33: get metric catalog

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-33 [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
- Goal: not stated [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
- Actors: Any authenticated user [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
- Trigger: Any authenticated user starts "get metric catalog" on Gadget editor [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
- Confidence: inferred [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L618-L618)

#### Main Flow

1. Any authenticated user starts "get metric catalog" on Gadget editor. [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system calls GET /api/v1/gadget-templates. [dashboard/api.ts:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L541-L541)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Gadget editor [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567)



### UC-OTH-43: open event stream

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-43 [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
- Goal: not stated [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
- Actors: Any authenticated user [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
- Trigger: Any authenticated user starts "open event stream" on Consume with resume [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
- Confidence: inferred [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)

#### Main Flow

1. Any authenticated user starts "open event stream" on Consume with resume. [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
2. The system calls GET /api/v1/responses/{responseId}/events. [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)
3. The system checks a condition that the request must meet. [chat/api.ts:779-788](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L779-L788)
4. The system checks a condition that the request must meet. [chat/api.ts:791-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L791-L794)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (error). [chat/api.ts:779-788](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L779-L788)
- If the condition is not met, the request is rejected (error). [chat/api.ts:791-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L791-L794)

#### Business Rules

- BR-OTH-43: Rejected when no readable stream reader can be obtained from the response body [chat/api.ts:791-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L791-L794)
- BR-OTH-44: Rejected when the streaming response is not successful [chat/api.ts:779-788](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L779-L788)

#### Screens

- Consume with resume [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761)



### UC-OTH-44: build google books request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-44 [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
- Goal: not stated [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
- Actors: Any authenticated user [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
- Trigger: Any authenticated user starts "build google books request" on the screen [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
- Confidence: inferred [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)

#### Main Flow

1. Any authenticated user starts "build google books request" on the screen. [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)
2. The system checks that the request does not break this rule: Google Books requires a query or subject. [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393)
3. The system checks a condition that the request must meet. [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
4. The system checks a condition that the request must meet. [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)
5. The system calls GET /books/v1/volumes. [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Google Books requires a query or subject". [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393)
- If the condition is not met, the request is rejected (provider payload error). (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)
- Internal checks: BR-GEN-2007, BR-GEN-2361 [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84) [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)

#### Business Rules

- BR-GEN-2007: Rejected when the API key is empty, longer than 256 characters, contains non-printable characters, or has leading or trailing whitespace (code coingecko_key_invalid) [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84)
- BR-GEN-229: Google Books query or subject is invalid [connectors/provider_options_media.py:394-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L394-L401)
- BR-GEN-2361: Rejected when the secret is empty, longer than the maximum key length, not printable, or has leading or trailing whitespace [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
- BR-GEN-2620: Rejected with "Google Books requires a query or subject" when neither a query nor a subject is provided [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393)
- BR-GEN-551: REST credential is invalid [providers/keyed.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L112-L112) [connectors/credentials.py:181-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L181-L184)
- BR-GEN-552: Secret is required [providers/keyed.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L111-L111)
- BR-OTH-46: Rejected when the URL does not contain the path placeholder for the named secret in curly braces (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211)



### UC-OTH-38: drive fetch changes page

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-38 [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- Goal: not stated [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- Actors: Any authenticated user [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- Trigger: Any authenticated user starts "drive fetch changes page" on Native google [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
- Confidence: inferred [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

> Note: flow may be incomplete [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Main Flow

1. Any authenticated user starts "drive fetch changes page" on Native google. [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)
2. The system calls GET /changes. [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337)
3. The system checks a condition that the request must meet. [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
4. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
5. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
6. The system checks a condition that the request must meet. [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
7. The system checks that the request does not break this rule: drive_next_token_invalid. [providers/google_api.py:1355-1356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1355-L1356)
8. The system calls GET /files/{id}/export, GET /files/{id}?alt=media. [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (receipt pause). [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- If the condition is not met, the request is rejected (rest collection incomplete). [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
- If the condition is not met, the request is rejected (google provider error). [providers/google_api.py:133-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L133-L134)
- If the condition is not met, the request is rejected (google provider error). [providers/google_api.py:1355-1356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1355-L1356)
- If the condition is not met, the request is rejected (google provider error). [providers/google_api.py:950-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L950-L951)
- If the condition is not met, the request is rejected (rest collection incomplete). [providers/google_api.py:958-959](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L958-L959)
- Internal checks: BR-GEN-1111, BR-GEN-1643, BR-GEN-1998, BR-OTH-108, BR-OTH-116, BR-OTH-132, BR-OTH-133, BR-OTH-160, BR-OTH-161, BR-OTH-175, BR-OTH-181, BR-OTH-195, BR-OTH-199, BR-OTH-200, BR-OTH-201, BR-OTH-206, BR-OTH-214, BR-OTH-219, BR-OTH-220, BR-OTH-224, BR-OTH-226, BR-OTH-227, BR-OTH-56, BR-OTH-59, BR-OTH-78, BR-OTH-87, BR-OTH-91 [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368)

#### Postconditions

- The system calls GET /files/{id}/export, GET /files/{id}?alt=media. [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Business Rules

- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the returned code is absent [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1643: Rejected when the accumulated response body size is greater than the maximum allowed bytes [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1998: Rejected when the destination addresses are empty, or any address is not a public address (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-10: Drive_file_identity_invalid [providers/google_api.py:952-953](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L952-L953)
- BR-OTH-108: Rejected when the already-read response content is larger than the allowed maximum byte count [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- BR-OTH-113: Rejected when the decoded text length exceeds 1_000_000 characters [providers/google_api.py:958-959](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L958-L959)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-124: Rejected when there is no next page and the new start token is missing or not a non-empty string (code drive_next_token_invalid) [providers/google_api.py:1355-1356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1355-L1356)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-133: Rejected when the redirect is not followable or no location is supplied (code redirect_blocked) [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211)
- BR-OTH-139: Rejected when the file is not a dictionary, or its identifier is missing, not a string, or blank (code drive_file_invalid) [providers/google_api.py:950-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L950-L951)
- BR-OTH-149: Rejected when the page token value is present but is either not a string or is an empty string [providers/google_api.py:133-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L133-L134)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-175: Rejected when the parsed timestamp has no timezone information (only when `isinstance(value, str) and value`) [providers/google_api.py:152-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L152-L153)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-195: Rejected when the revision returned by the provider terms check differs from the expected terms revision (code terms_changed) [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- BR-OTH-199: Rejected when renewing the scheduler admission for the request does not succeed (code admission_lost) [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- BR-OTH-200: Rejected when the request scheme is https and the redirect target does not use https (code redirect_blocked) [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214)
- BR-OTH-201: Rejected when the URL scheme is neither http nor https, or it has no hostname, or includes a username or password (code url_not_allowed) [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- BR-OTH-206: Rejected when the captured operation is set and differs from the credential operation ID (only when `credential_operation_id is not None`) [_collection/base.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L241-L242)
- BR-OTH-211: Rejected when the number of requests has reached the per-receipt request cap [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- BR-OTH-212: Rejected when the total transport bytes exceed the maximum total bytes allowed [providers/workspace_apps.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L83-L84) [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
- BR-OTH-214: Rejected when the source does not exist (code source_inactive) [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- BR-OTH-219: Rejected when the current time is past the request deadline [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and tool calling is recorded as unsupported for this model [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: The condition of this rule could not be worded in business terms. (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when this is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-227: Rejected when the status is 429 [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288)
- BR-OTH-42: X rate limit remaining must be at most 6 characters long [providers/rest.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L94-L94)
- BR-OTH-56: Rejected when the advertised content length is a plain number greater than the maximum allowed bytes [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the error's status code is 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the exception's underlying cause is an endpoint network policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-91: Rejected when both a JSON body and a request body are supplied (code request_body_conflict) [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)

#### Screens

- Native google [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)

#### Open Questions

- flow may be incomplete [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-42: tmdb url

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-42 [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
- Goal: not stated [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
- Actors: Any authenticated user [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
- Trigger: Any authenticated user starts "tmdb url" on Run coingecko [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
- Confidence: inferred [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)

#### Main Flow

1. Any authenticated user starts "tmdb url" on Run coingecko. [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)
2. The system checks that the request does not break this rule: TMDB certification requires a certification country. [connectors/provider_options_media.py:499-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L499-L499)
3. The system checks that the request does not break this rule: TMDB certification is unavailable in changes mode. [connectors/provider_options_media.py:500-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L500-L501)
4. The system calls GET /discover/movie\|tv, GET /movie/changes. [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "TMDB certification requires a certification country". [connectors/provider_options_media.py:499-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L499-L499)
- If the condition is not met, the system shows "TMDB certification is unavailable in changes mode". [connectors/provider_options_media.py:500-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L500-L501)

#### Postconditions

- The system calls GET /discover/movie\|tv, GET /movie/changes. [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226)

#### Business Rules

- BR-OTH-130: Rejected with "TMDB certification requires a certification country" when the TMDB certification country is not provided [connectors/provider_options_media.py:499-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L499-L499)
- BR-OTH-184: Rejected with "TMDB certification is unavailable in changes mode" when the provider is TMDB movies and the mode is changes [connectors/provider_options_media.py:500-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L500-L501)

#### Screens

- Run coingecko [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207)



### UC-OTH-45: usgs request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-45 [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
- Goal: not stated [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
- Actors: Any authenticated user [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
- Trigger: Any authenticated user starts "usgs request" on the screen [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
- Confidence: inferred [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)

#### Main Flow

1. Any authenticated user starts "usgs request" on the screen. [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)
2. The system calls GET https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_day.geojson. [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30)



### UC-OTH-36: expand folder children

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-36 [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- Goal: not stated [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- Actors: Any authenticated user [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- Trigger: Any authenticated user starts "expand folder children" on Expand drive scope [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
- Confidence: inferred [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

> Note: flow may be incomplete [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

#### Main Flow

1. Any authenticated user starts "expand folder children" on Expand drive scope. [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
2. The system checks a condition that the request must meet. [providers/google_api.py:1068-1069](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1068-L1069)
3. The system calls GET /files. [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)
4. The system checks a condition that the request must meet. [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
5. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
6. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
7. The system checks a condition that the request must meet. [providers/google_api.py:1090-1091](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1090-L1091)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (rest collection incomplete). [providers/google_api.py:1068-1069](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1068-L1069)
- If the condition is not met, the request is rejected (receipt pause). [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- If the condition is not met, the request is rejected (rest collection incomplete). [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
- If the condition is not met, the request is rejected (rest collection incomplete). [providers/google_api.py:1090-1091](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1090-L1091)
- If the condition is not met, the request is rejected (google provider error). [providers/google_api.py:133-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L133-L134)
- Internal checks: BR-GEN-1111, BR-GEN-1643, BR-GEN-1998, BR-OTH-108, BR-OTH-116, BR-OTH-132, BR-OTH-133, BR-OTH-160, BR-OTH-161, BR-OTH-181, BR-OTH-195, BR-OTH-199, BR-OTH-200, BR-OTH-201, BR-OTH-206, BR-OTH-214, BR-OTH-219, BR-OTH-220, BR-OTH-224, BR-OTH-226, BR-OTH-227, BR-OTH-56, BR-OTH-59, BR-OTH-78, BR-OTH-87, BR-OTH-91 [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368)

#### Business Rules

- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the returned code is absent [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1643: Rejected when the accumulated response body size is greater than the maximum allowed bytes [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1998: Rejected when the destination addresses are empty, or any address is not a public address (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-102: Rejected when the combined count of collected files and visited folders is greater than the maximum record limit [providers/google_api.py:1090-1091](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1090-L1091)
- BR-OTH-108: Rejected when the already-read response content is larger than the allowed maximum byte count [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-133: Rejected when the redirect is not followable or no location is supplied (code redirect_blocked) [providers/rest.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L210-L211)
- BR-OTH-149: Rejected when the page token value is present but is either not a string or is an empty string [providers/google_api.py:133-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L133-L134)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-172: Rejected when the page count is greater than the maximum allowed pages [providers/google_api.py:1068-1069](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1068-L1069)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-195: Rejected when the revision returned by the provider terms check differs from the expected terms revision (code terms_changed) [_collection/base.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L313-L314)
- BR-OTH-199: Rejected when renewing the scheduler admission for the request does not succeed (code admission_lost) [_collection/base.py:300-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L300-L301)
- BR-OTH-200: Rejected when the request scheme is https and the redirect target does not use https (code redirect_blocked) [providers/rest.py:213-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L213-L214)
- BR-OTH-201: Rejected when the URL scheme is neither http nor https, or it has no hostname, or includes a username or password (code url_not_allowed) [providers/rest.py:189-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L189-L195)
- BR-OTH-206: Rejected when the captured operation is set and differs from the credential operation ID (only when `credential_operation_id is not None`) [_collection/base.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L241-L242)
- BR-OTH-211: Rejected when the number of requests has reached the per-receipt request cap [providers/google_api.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L96-L97)
- BR-OTH-212: Rejected when the total transport bytes exceed the maximum total bytes allowed [providers/workspace_apps.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L83-L84) [providers/google_api.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L110-L111)
- BR-OTH-214: Rejected when the source does not exist (code source_inactive) [_collection/base.py:306-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L306-L307)
- BR-OTH-219: Rejected when the current time is past the request deadline [_collection/base.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/base.py#L292-L293)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and tool calling is recorded as unsupported for this model [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: The condition of this rule could not be worded in business terms. (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when this is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-227: Rejected when the status is 429 [providers/rest.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L287-L288)
- BR-OTH-42: X rate limit remaining must be at most 6 characters long [providers/rest.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L94-L94)
- BR-OTH-56: Rejected when the advertised content length is a plain number greater than the maximum allowed bytes [providers/rest.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L302-L303)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the error's status code is 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the exception's underlying cause is an endpoint network policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-91: Rejected when both a JSON body and a request body are supplied (code request_body_conflict) [providers/rest.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L145-L146)

#### Screens

- Expand drive scope [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)

#### Open Questions

- flow may be incomplete [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-46: test keyed transport pins and does not log key

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-46 [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
- Goal: not stated [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
- Actors: Any authenticated user [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
- Trigger: Any authenticated user starts "test keyed transport pins and does not log key" on the screen [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
- Confidence: inferred [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)

#### Main Flow

1. Any authenticated user starts "test keyed transport pins and does not log key" on the screen. [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
2. The system checks that the request does not break this rule: weather_tile_invalid. [connectors/live_map.py:387-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L387-L388)
3. The system calls GET /map/{layer}/{z}/{x}/{y}.png. [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)
4. The system checks that the request does not break this rule: url_not_allowed. [connectors/live_map.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L348-L349)
5. The system checks that the request does not break this rule: weather_response_invalid. [connectors/live_map.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L391-L392)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (value error). [connectors/live_map.py:387-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L387-L388)
- If the condition is not met, the request is rejected (rest unsafe destination). [connectors/live_map.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L348-L349)
- If the condition is not met, the request is rejected (provider rate limited). [connectors/live_map.py:366-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L366-L367)
- If the condition is not met, the request is rejected (rest unsafe destination). [connectors/live_map.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L368-L369)
- If the condition is not met, the request is rejected (rest provider http error). [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371)
- If the condition is not met, the request is rejected (value error). [connectors/live_map.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L391-L392)
- Internal checks: BR-GEN-1643, BR-GEN-1998, BR-OTH-108, BR-OTH-117, BR-OTH-168, BR-OTH-173, BR-OTH-174, BR-OTH-203, BR-OTH-217, BR-OTH-66 [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)

#### Business Rules

- BR-GEN-1643: Rejected when the accumulated response body size is greater than the maximum allowed bytes [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1998: Rejected when the destination addresses are empty, or any address is not a public address (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-2703: Rejected when the response status is 429 [providers/feed_catalog.py:362-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L362-L364) [connectors/live_map.py:366-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L366-L367)
- BR-GEN-2704: Rejected when the response status is 400 or higher [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371) [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
- BR-OTH-108: Rejected when the already-read response content is larger than the allowed maximum byte count [providers/rest.py:361-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L361-L362)
- BR-OTH-117: Rejected when the provider rate-limit item fails to match the expected format (code provider_rate_deadline_invalid) [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386)
- BR-OTH-129: Rejected when the response body does not begin with the PNG file signature (code weather_response_invalid) [connectors/live_map.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L391-L392)
- BR-OTH-168: Rejected when the provided provider time value is empty [providers/feed_catalog.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L302-L303)
- BR-OTH-173: Rejected when the parsed time is absent (code provider_rate_deadline_invalid) [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415)
- BR-OTH-174: Rejected when the parsed value has no timezone information or its UTC offset cannot be determined [providers/feed_catalog.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L311-L312)
- BR-OTH-177: Rejected when the URL scheme is not https, it has no host, or it includes a username or password (code url_not_allowed) [connectors/live_map.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L348-L349)
- BR-OTH-203: Rejected when the requested number of seconds is zero or negative (code provider_rate_deadline_invalid) [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421)
- BR-OTH-217: Rejected when the standard reset interval in seconds is zero or negative (code provider_rate_deadline_invalid) [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452)
- BR-OTH-51: Rejected when the response status code is at least 300 and below 400 (code redirect_blocked) [connectors/live_map.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L368-L369) [providers/local_services.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L140-L141)
- BR-OTH-66: Rejected when the same rate-limit bucket appears more than once in the structured limit (code provider_rate_deadline_invalid) [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389)
- BR-OTH-96: Rejected when the tile layer is unknown, the zoom level is outside 0 to 18, the tile column or row is outside the range for that zoom level, or the API key is empty (code weather_tile_invalid) [connectors/live_map.py:387-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L387-L388)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389)



### UC-OTH-31: list models

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-31 [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
- Goal: not stated [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
- Actors: Any authenticated user [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
- Trigger: Any authenticated user starts "list models" on Anthropic messages protocol list models [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
- Confidence: inferred [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)

#### Main Flow

1. Any authenticated user starts "list models" on Anthropic messages protocol list models. [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
2. The system calls GET /models. [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)
3. The system checks that the request does not break this rule: hardcover_mode_required. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
4. The system recalculates where.rating gte. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
5. The system checks a condition that the request must meet. [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
6. The system checks that the request does not break this rule: Model gateway returned an invalid response. [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (value error). [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- If the condition is not met, the system shows "Model gateway returned an invalid response". [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Business Rules

- BR-GEN-1913: Rejected when the Hardcover mode is neither catalog nor upcoming (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2704: Rejected when the response status is 400 or higher [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371) [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
- BR-GEN-3650: Media proxy and tile retrieval, crawling agent reads for an instance, creating messages, lookups and listing models are covered by this calculation. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-OTH-191: Rejected with "Model gateway returned an invalid response" (condition: response.json() raises ValueError) [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Screens

- Anthropic messages protocol list models [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622)



### UC-OTH-37: get page

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-37 [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
- Goal: not stated [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
- Actors: Any authenticated user [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
- Trigger: Any authenticated user starts "get page" on Native github releases [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
- Confidence: inferred [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)

#### Main Flow

1. Any authenticated user starts "get page" on Native github releases. [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
2. The system calls GET /repos/{owner}/{repository}/releases. [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)
3. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system checks a condition that the request must meet. [providers/social.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L132-L139)
6. The system checks that the request does not break this rule: github_provider_unavailable. [providers/social.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L140-L141)
7. The system checks that the request does not break this rule: github_response_too_large. [providers/social.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L145-L146)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Original provider Source/configuration changed". [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- If the condition is not met, the system shows "Original world credential changed". [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- If the condition is not met, the system shows "Original collection reservation changed". [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- If the condition is not met, the request is rejected (provider rate limited). [providers/social.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L132-L139)
- If the condition is not met, the request is rejected (value error). [providers/social.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L140-L141)
- If the condition is not met, the request is rejected (value error). [providers/social.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L145-L146)
- If the condition is not met, the system shows "Original native credential changed". (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- If the condition is not met, the system shows "Original GitHub grant changed". (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)
- Internal checks: BR-GEN-1111, BR-GEN-2256, BR-GEN-2910, BR-OTH-116, BR-OTH-117, BR-OTH-132, BR-OTH-160, BR-OTH-161, BR-OTH-168, BR-OTH-173, BR-OTH-174, BR-OTH-181, BR-OTH-203, BR-OTH-217, BR-OTH-220, BR-OTH-224, BR-OTH-226, BR-OTH-59, BR-OTH-66, BR-OTH-78, BR-OTH-87 [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)

#### Business Rules

- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the returned code is absent [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-1222: Rejected with "Original GitHub grant changed" when the current binding differs from the GitHub fence, or the grant is missing, or the GitHub binding differs from the grant's operation and token revision (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)
- BR-GEN-1230: Rejected with "Original native credential changed" (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- BR-GEN-1238: Rejected with "Original provider Source/configuration changed" when the current source differs from the source fence, or no provisioning row exists, or the collection fence is not satisfied for the source [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- BR-GEN-2023: Rejected with "Original collection reservation changed" when the connector collection reservation cannot be validated against the access fence, source fence and request reference [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3002: Rejected with "Original world credential changed" when the source provider is alpha_vantage and the world operation ID is not a UUID or the world credential operation fails validation for the source, its source generation, connector revision, expected operation, scope, workspace mode, access fence and source fence [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-117: Rejected when the provider rate-limit item fails to match the expected format (code provider_rate_deadline_invalid) [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-168: Rejected when the provided provider time value is empty [providers/feed_catalog.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L302-L303)
- BR-OTH-173: Rejected when the parsed time is absent (code provider_rate_deadline_invalid) [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415)
- BR-OTH-174: Rejected when the parsed value has no timezone information or its UTC offset cannot be determined [providers/feed_catalog.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L311-L312)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-192: Rejected when the response status is 429, or the response status is 403 and either the remaining rate-limit header value is '0' or a Retry-After header is present [providers/social.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L132-L139)
- BR-OTH-193: The condition of this rule could not be worded in business terms. (code github_provider_unavailable) [providers/social.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L140-L141)
- BR-OTH-203: Rejected when the requested number of seconds is zero or negative (code provider_rate_deadline_invalid) [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421)
- BR-OTH-217: Rejected when the standard reset interval in seconds is zero or negative (code provider_rate_deadline_invalid) [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and tool calling is recorded as unsupported for this model [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: The condition of this rule could not be worded in business terms. (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when this is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-66: Rejected when the same rate-limit bucket appears more than once in the structured limit (code provider_rate_deadline_invalid) [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the error's status code is 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the exception's underlying cause is an endpoint network policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-99: Rejected when the accumulated page body size exceeds the smaller of the page size cap and the byte limit (code github_response_too_large) [providers/social.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L145-L146)

#### Screens

- Native github releases [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127)



### UC-OTH-41: collect world data

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-41 [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- Goal: not stated [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- Actors: Any authenticated user [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- Trigger: Any authenticated user starts "collect world data" on Native world data [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- Confidence: inferred [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

> Note: +1 more in the rule catalogue [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
> Note: flow may be incomplete [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

#### Main Flow

1. Any authenticated user starts "collect world data" on Native world data. [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
2. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
4. The system checks that the request does not break this rule: collected_at must be timezone-aware. [providers/world_data.py:483-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L483-L484)
5. The system calls GET https://api.open-meteo.com/v1/forecast. [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
6. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
7. The system recalculates region, remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [providers/world_data.py:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L356-L356)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "collected_at must be timezone-aware". [providers/world_data.py:483-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L483-L484)
- If the condition is not met, the system shows "Original provider Source/configuration changed". [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- If the condition is not met, the system shows "Original world credential changed". [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- If the condition is not met, the system shows "Original collection reservation changed". [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- If the condition is not met, the request is rejected (value error). [providers/world_data.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L193-L194)
- If the condition is not met, the request is rejected (value error). [providers/world_data.py:200-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L200-L201)
- If the condition is not met, the request is rejected (value error). [providers/world_data.py:115-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L115-L122)
- If the condition is not met, the request is rejected (value error). [providers/world_data.py:525-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L525-L526)
- If the condition is not met, the request is rejected (provider rate limited). [providers/world_data.py:537-538](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L537-L538)
- If the condition is not met, the request is rejected (value error). [providers/world_data.py:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L275-L277)
- If the condition is not met, the system shows "Original native credential changed". (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- If the condition is not met, the system shows "Original GitHub grant changed". (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)
- If the condition is not met, the request is rejected (value error). (only when `envelope is not None`) [providers/world_data.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L252-L253)
- Internal checks: BR-GEN-2538, BR-GEN-747, BR-GEN-792, BR-OTH-116, BR-OTH-117, BR-OTH-132, BR-OTH-160, BR-OTH-161, BR-OTH-168, BR-OTH-173, BR-OTH-174, BR-OTH-181, BR-OTH-203, BR-OTH-217, BR-OTH-220, BR-OTH-224, BR-OTH-226, BR-OTH-59, BR-OTH-66, BR-OTH-78, BR-OTH-87 [connectors/credentials.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L77-L86) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)

#### Business Rules

- BR-GEN-1222: Rejected with "Original GitHub grant changed" when the current binding differs from the GitHub fence, or the grant is missing, or the GitHub binding differs from the grant's operation and token revision (only when `github_fence is not None`) [connectors/native_fetch.py:405-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L405-L410)
- BR-GEN-1230: Rejected with "Original native credential changed" (only when `native_snapshot is not None`) [connectors/native_fetch.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L365-L366)
- BR-GEN-1238: Rejected with "Original provider Source/configuration changed" when the current source differs from the source fence, or no provisioning row exists, or the collection fence is not satisfied for the source [connectors/native_fetch.py:343-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L343-L355)
- BR-GEN-2023: Rejected with "Original collection reservation changed" when the connector collection reservation cannot be validated against the access fence, source fence and request reference [connectors/native_fetch.py:411-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L411-L421)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2538: Rejected when the decrypted credential input's source identifier differs from the requested source, its slot differs, its operation identifier differs, or its request or binding section is not a mapping [connectors/credentials.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L77-L86)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3002: Rejected with "Original world credential changed" when the source provider is alpha_vantage and the world operation ID is not a UUID or the world credential operation fails validation for the source, its source generation, connector revision, expected operation, scope, workspace mode, access fence and source fence [connectors/native_fetch.py:367-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L367-L381)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-747: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-792: Rejected when the source type is missing or is manual (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-117: Rejected when the provider rate-limit item fails to match the expected format (code provider_rate_deadline_invalid) [providers/feed_catalog.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L385-L386)
- BR-OTH-123: Rejected when a provider rate-limit next-eligible day is present [providers/world_data.py:537-538](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L537-L538)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-137: Rejected when the decoded provider body is not a dictionary (code world_data_response_invalid) [providers/world_data.py:200-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L200-L201)
- BR-OTH-141: Rejected when the metadata or daily time series section of the response is not an object (code alpha_vantage_response_invalid) [providers/world_data.py:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L275-L277)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-168: Rejected when the provided provider time value is empty [providers/feed_catalog.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L302-L303)
- BR-OTH-173: Rejected when the parsed time is absent (code provider_rate_deadline_invalid) [providers/feed_catalog.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L414-L415)
- BR-OTH-174: Rejected when the parsed value has no timezone information or its UTC offset cannot be determined [providers/feed_catalog.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L311-L312)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-203: Rejected when the requested number of seconds is zero or negative (code provider_rate_deadline_invalid) [providers/feed_catalog.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L420-L421)
- BR-OTH-217: Rejected when the standard reset interval in seconds is zero or negative (code provider_rate_deadline_invalid) [providers/feed_catalog.py:451-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L451-L452)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and tool calling is recorded as unsupported for this model [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: The condition of this rule could not be worded in business terms. (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when this is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-247: This calculation rule applies to collecting world data. [providers/world_data.py:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L356-L356)
- BR-OTH-33: Alpha_vantage_result_exceeds_point_limit [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- BR-OTH-34: World_data_response_too_large [providers/world_data.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L193-L194)
- BR-OTH-39: Open_meteo_time_scope_invalid [providers/world_data.py:386-391](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L386-L391)
- BR-OTH-47: Rejected when the provider message contains "premium" or "entitlement" in any letter case (code alpha_vantage_entitlement_unavailable) (only when `envelope is not None`) [providers/world_data.py:254-255](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L254-L255)
- BR-OTH-58: Rejected when the API key is not a text value, the stored binding is not for the Alpha Vantage provider, or the binding's source generation, configuration revision or key fingerprint does not match the current source, revision or key (code alpha_vantage_credentials_unavailable) [providers/world_data.py:115-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L115-L122)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-66: Rejected when the same rate-limit bucket appears more than once in the structured limit (code provider_rate_deadline_invalid) [providers/feed_catalog.py:388-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L388-L389)
- BR-OTH-67: Rejected with "collected_at must be timezone-aware" when the collection time lacks a timezone or utc offset [providers/macro.py:199-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/macro.py#L199-L200) [providers/feed_catalog.py:1042-1043](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L1042-L1043)
- BR-OTH-70: Rejected when no Alpha Vantage credential is available (code alpha_vantage_credentials_required) [providers/world_data.py:525-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L525-L526)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the error's status code is 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-82: The condition of this rule could not be worded in business terms. (code alpha_vantage_symbol_or_endpoint_unavailable) (only when `envelope is not None`) [providers/world_data.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L252-L253)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the exception's underlying cause is an endpoint network policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OTH-97: Rejected when the accumulated world data provider response body is greater than the maximum response size in bytes (code world_data_response_too_large) [providers/world_data.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L193-L194)

#### Screens

- Native world data [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)

#### Open Questions

- +1 more in the rule catalogue [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)
- flow may be incomplete [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OTH-47: build mal request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-47 [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
- Goal: not stated [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
- Actors: Any authenticated user [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
- Trigger: Any authenticated user starts "build mal request" on the screen [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
- Confidence: inferred [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)

#### Main Flow

1. Any authenticated user starts "build mal request" on the screen. [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)
2. The system checks that the request does not break this rule: MAL ranking target is invalid. [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376)
3. The system checks a condition that the request must meet. [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
4. The system checks a condition that the request must meet. [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)
5. The system calls GET /v2/{path}. [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "MAL ranking target is invalid". (only when `mode in (None, "ranking")`) [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376)
- If the condition is not met, the request is rejected (provider payload error). (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)
- Internal checks: BR-GEN-2007, BR-GEN-2361 [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84) [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)

#### Business Rules

- BR-GEN-2007: Rejected when the API key is empty, longer than 256 characters, contains non-printable characters, or has leading or trailing whitespace (code coingecko_key_invalid) [providers/crypto.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/crypto.py#L83-L84)
- BR-GEN-2361: Rejected when the secret is empty, longer than the maximum key length, not printable, or has leading or trailing whitespace [providers/keyed.py:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L110-L116)
- BR-GEN-3230: Rejected with "MAL ranking target is invalid" when in ranking mode, a season year or season is set, or a ranking type is set that is not among the allowed ranking types (only when `mode in (None, "ranking")`) [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376)
- BR-GEN-551: REST credential is invalid [providers/keyed.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L112-L112) [connectors/credentials.py:181-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L181-L184)
- BR-GEN-552: Secret is required [providers/keyed.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L111-L111)
- BR-OTH-46: Rejected when the URL does not contain the path placeholder for the named secret in curly braces (only when `kind == "path" and name`) [providers/keyed.py:137-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/keyed.py#L137-L138)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82)



### UC-OTH-39: youtube fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-39 [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
- Goal: not stated [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
- Actors: Any authenticated user [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
- Trigger: Any authenticated user starts "youtube fetch" on Native keyed media [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
- Confidence: inferred [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)

#### Main Flow

1. Any authenticated user starts "youtube fetch" on Native keyed media. [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)
2. The system calls GET /youtube/v3/{endpoint}. [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)

#### Screens

- Native keyed media [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217)



### UC-OTH-40: collect fhir observations

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-40 [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
- Goal: not stated [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
- Actors: Any authenticated user [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
- Trigger: Any authenticated user starts "collect fhir observations" on Native local service [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
- Confidence: inferred [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

> Note: flow may be incomplete [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

#### Main Flow

1. Any authenticated user starts "collect fhir observations" on Native local service. [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
2. The system checks that the request does not break this rule: patient_id_invalid. [providers/local_services.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L366)
3. The system recalculates floor. [providers/local_services.py:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L370-L370)
4. The system checks that the request does not break this rule: collection_time_invalid. [providers/local_services.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L371-L372)
5. The system calls GET {base_path}/Observation. [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)
6. The system checks that the request does not break this rule: pagination_loop. [providers/local_services.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L386-L387)
7. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
8. The system recalculates remaining. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L366)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:62-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L62-L70)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L371-L372)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L386-L387)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L179-L180)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L78-L79)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L140-L141)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:142-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L142-L143)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:393-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L393-L398)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L263-L264)
- If the condition is not met, the request is rejected (local service error). [providers/local_services.py:422-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L422-L427)
- If the condition is not met, the request is rejected (local service error). (only when `mapped is not None`) [providers/local_services.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L404-L405)
- Internal checks: BR-GEN-1111, BR-GEN-747, BR-GEN-792, BR-OTH-116, BR-OTH-132, BR-OTH-160, BR-OTH-161, BR-OTH-181, BR-OTH-220, BR-OTH-224, BR-OTH-226, BR-OTH-59, BR-OTH-78, BR-OTH-87 [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)

#### Business Rules

- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the returned code is absent [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-747: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-792: Rejected when the source type is missing or is manual (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-106: Rejected when more than 500 observation records have been mapped from the bundle (code record_limit_exceeded) (only when `mapped is not None`) [providers/local_services.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L404-L405)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-134: Rejected when the decoded bundle is not a dictionary, its resource type is not Bundle, or its entry field is not a list (code fhir_bundle_invalid) [providers/local_services.py:393-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L393-L398)
- BR-OTH-142: Rejected when the resource is not an object or its resource type is not "Observation" [providers/local_services.py:265-266](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L265-L266)
- BR-OTH-154: Rejected when the patient identifier is empty, contains a slash, or is longer than 128 characters (code patient_id_invalid) [providers/local_services.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L366)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-17: Max bytes has a value limit [providers/local_services.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L179-L179)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-188: Rejected when the Observation's subject reference differs from the reference to this patient [providers/local_services.py:269-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L269-L270)
- BR-OTH-194: Rejected when the response status is 401 or 403 (code authorization_rejected) [providers/local_services.py:142-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L142-L143)
- BR-OTH-202: Rejected when the configured origin scheme is neither http nor https, or the host is empty, or it includes a username or password, or the port is below 1 or above 65535 (code configured_origin_invalid) [providers/local_services.py:62-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L62-L70)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and tool calling is recorded as unsupported for this model [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: The condition of this rule could not be worded in business terms. (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when this is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-27: Patient id must be at most 128 characters long [providers/local_services.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L365-L365)
- BR-OTH-50: Rejected when the requested response byte limit is not between 1 and the maximum response size (code response_limit_invalid) [providers/local_services.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L179-L180)
- BR-OTH-51: Rejected when the response status code is at least 300 and below 400 (code redirect_blocked) [connectors/live_map.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L368-L369) [providers/local_services.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L140-L141)
- BR-OTH-52: Rejected when the next page link is not a string, or its origin differs from the original origin, or its path differs from the expected observation path (code pagination_origin_changed) [providers/local_services.py:422-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L422-L427)
- BR-OTH-54: Rejected when the origin of the request URL differs from the expected configured origin (code origin_changed) [providers/local_services.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L78-L79)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-68: Rejected when the collection timestamp has no timezone information (code collection_time_invalid) [providers/local_services.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L263-L264)
- BR-OTH-72: Rejected when the current page has already been visited during the FHIR observation collection (code pagination_loop) [providers/local_services.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L386-L387)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the error's status code is 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-83: The condition of this rule could not be worded in business terms. (code collection_time_invalid) [providers/local_services.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L371-L372)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the exception's underlying cause is an endpoint network policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)

#### Screens

- Native local service [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

#### Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)

#### Open Questions

- flow may be incomplete [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382)


> Coverage: the analysed code path for this use case is incomplete.


## Screens

| Screen | Route |
|---|---|
| Action row  | — |
| Anthropic messages protocol list models  | — |
| Conversation agent activity  | — |
| Gadget editor  | — |
| Global settings content [global/page.tsx:53-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L53-L140) | — |
| Trip images handler run  | — |
| Expand drive scope  | — |
| Fetch static target permit  | — |
| Native github releases  | — |
| Native google  | — |
| Native keyed media  | — |
| Native local service  | — |
| Native world data  | — |
| Run coingecko  | — |
| Run telegram  | — |
| Assistant theme banner [chat/assistant-theme-banner.tsx:78-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L78-L95) | — |
| Consume with resume  | — |
| Local weather route  | — |
| Pick phone [pick/pick-phone.tsx:26-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L26-L95) | — |
| Rest test  | — |
| Revoke github grant  | — |
| Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32) | — |
| Wake packaged collection  | — |

## Data

- Sign-in session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- BrowserPageEvidence 
- Connector Capacity Slot [connectors/models.py:861-908](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L861-L908)
- ConnectorCollectionRequest 
- ConnectorSchedule 
- connector workspace dispatch [connectors/models.py:911-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L911-L920)
- test claims use keyset and coalesce events 
- Maintenance Summary [observability/models.py:13-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/models.py#L13-L29)
- ModuleLifecycleRecord 
- User account [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- SearchIndexItem 
- automation run 
- _W 
- shared quota deferral 

## Rules

The business rules of this feature are listed in [Business Rules: Personal Data Collection, Search and Chat Workspace](fn-rules--cap-d0941e68) [temporal/routes.py:165-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L190) [providers/google_api.py:1243-1243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1243-L1243).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-1 | Which business capability do the labels of cap-d0941e68 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-OTH-12 | — [chat/signals.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/signals.py#L126-L126) |
| UC-OTH-13 | — [news/descriptor.py:52-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/descriptor.py#L52-L58) |
| UC-OTH-27 | `run_realtime_wakeup_listener` [realtime/routes.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L119-L119) |
| UC-OTH-14 | — [indexing/_runner.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py#L47-L47) |
| UC-OTH-10 | `agent_read_status` [connectors/crawl.py:774-775](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L774-L775) |
| UC-OTH-21 | `list_sessions` [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| UC-OTH-11 | `changes` [temporal/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L165-L166) |
| UC-OTH-19 | `index_status` [search/routes.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L198-L199) |
| UC-OTH-22 | `list_timeline` [timeline/routes.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L95-L96) |
| UC-OTH-02 | `GET` [genui-frame/route.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/genui-frame/route.ts#L19-L19) |
| UC-OTH-18 | `get_github_webhook_status` [_routes/delivery.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L114-L115) |
| UC-OTH-03 | `MetricsMiddleware._scrape` [core/metrics_http.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/metrics_http.py#L98-L98) |
| UC-OTH-29 | `search_coingecko_coins` [_routes/config.py:635-636](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L635-L636) |
| UC-OTH-24 | `reset_github_sync` [_routes/oauth.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L348-L349) |
| UC-OTH-23 | `receive_github_webhook` [_routes/delivery.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/delivery.py#L46-L47) |
| UC-OTH-16 | `dispatch_due_collections` [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |
| UC-OTH-28 | `run_retention_maintenance` [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| UC-OTH-20 | — [workflows/ci.yml:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml#L11-L11) |
| UC-OTH-25 | `revoke_github_grant` [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) |
| UC-OTH-17 | `getLocalWeather` [dashboard/api.ts:673-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L673-L673) |
| UC-OTH-07 | `_drive_snapshot_phase` [providers/google_api.py:1262-1263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1262-L1263) |
| UC-OTH-15 | `decideAction` [automations/api.ts:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L218-L218) |
| UC-OTH-09 | `_telegram_call` [providers/telegram.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/telegram.py#L96-L96) |
| UC-OTH-04 | `OpenAICompatProtocol.create` [model_gateway/wire.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L99-L99) [model_gateway/wire.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/wire.py#L101-L101) |
| UC-OTH-06 | `_browser_control_callback` [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |
| UC-OTH-08 | `_post_wake` [service/packaged.py:49-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L49-L53) |
| UC-OTH-05 | `PickPhone.choose` [pick/pick-phone.tsx:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L79-L79) |
| UC-OTH-01 | `AssistantThemeBanner.keep` [chat/assistant-theme-banner.tsx:88-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/assistant-theme-banner.tsx#L88-L90) |
| UC-OTH-26 | `run` [sources/rest-sample-preview.tsx:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/rest-sample-preview.tsx#L46-L48) |
| UC-OTH-30 | `useUploadController.upload` [ingestion/upload.tsx:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L98-L98) |
| UC-OTH-34 | — [global/page.tsx:89-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/global/page.tsx#L89-L98) |
| UC-OTH-35 | — [chat/media.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L163-L163) [chat/media.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L172-L173) |
| UC-OTH-32 | — [agents/api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L116-L116) |
| UC-OTH-33 | — [dashboard/api.ts:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L572-L572) [dashboard/api.ts:567-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L567-L567) [dashboard/api.ts:541-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L541-L541) |
| UC-OTH-43 | — [chat/api.ts:761-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L761-L761) |
| UC-OTH-44 | — [providers/media_keyed_catalogs.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L211-L211) |
| UC-OTH-38 | — [providers/google_api.py:1336-1337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1336-L1337) [providers/google_api.py:1032-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1032-L1032) [providers/google_api.py:1026-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1026-L1028) |
| UC-OTH-42 | — [providers/media_movies_tv.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L226-L226) [providers/media_movies_tv.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L207-L207) |
| UC-OTH-45 | — [providers/disasters.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/disasters.py#L30-L30) |
| UC-OTH-36 | — [providers/google_api.py:1077-1077](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L1077-L1077) |
| UC-OTH-46 | — [connectors/live_map.py:389-389](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L389-L389) |
| UC-OTH-31 | — [model_gateway/anthropic.py:620-622](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L620-L622) |
| UC-OTH-37 | — [providers/social.py:125-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social.py#L125-L127) |
| UC-OTH-41 | — [providers/world_data.py:488-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L488-L489) |
| UC-OTH-47 | — [providers/media_keyed_catalogs.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_keyed_catalogs.py#L82-L82) |
| UC-OTH-39 | — [providers/media_native.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_native.py#L210-L217) |
| UC-OTH-40 | — [providers/local_services.py:380-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/local_services.py#L380-L382) |
