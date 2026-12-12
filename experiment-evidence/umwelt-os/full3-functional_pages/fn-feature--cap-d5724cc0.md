# External Source Content Collection

## What It Is For

External clients can also start manual collections through several entry points, including URL, provider, and feed-based sources. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) When a crawl request arrives, the feature collects the external source content that the request describes. [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75) Collected material is normalized into documents that the workspace can use, and those documents are staged and versioned for use. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) Collected content that is no longer needed can be removed when a cleanup request is received. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

## Who Uses It

- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-DAS-05 | Clean up collected document content | command | Message producer [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-06 | document.version.ready | command | Message producer [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-07 | Process external source crawl requests | command | Message producer [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75) |
| UC-DAS-08 | Consume uploaded document file notification | command | Message producer [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63) |
| UC-DAS-09 | Normalize collected external source material | command | Message producer [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81) |
| UC-DAS-10 | Process ingestion staging requests | command | Message producer [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69) |
| UC-DAS-11 | Consume source purge coverage messages | command | Message producer [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58) |
| UC-DAS-12 | Track source purge progress | command | Message producer [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52) |
| UC-DAS-13 | Purge requested source data | command | Message producer [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46) |
| UC-DAS-01 | Check service health | command | External client [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-14 | Check service health | command | External client [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-16 | GET /n8n/workflows/{source_id}/activation | command | External client [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) |
| UC-DAS-02 | Collect external REST source content | command | External client [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5) |
| UC-DAS-15 | Submit a rest sample request for an external source | command | External client [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309) |
| UC-DAS-30 | Validate an external workflow source | command | External client [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964) |
| UC-DAS-03 | Run scheduled external source collection | command | Timer [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) |
| UC-DAS-17 | Run periodic external source collection every 600000 ms | command | Timer [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396) |
| UC-DAS-18 | Run periodic external source collection every 300000 ms | command | Timer [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252) |
| UC-DAS-19 | Run periodic external source collection | command | Timer [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431) |
| UC-DAS-20 | Run scheduled external source collection | command | Timer [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335) |
| UC-DAS-04 | Run periodic external content collection | command | Timer [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4) |
| UC-DAS-21 | Run scheduled external source collection | command | Timer [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) |
| UC-DAS-22 | Run periodic external source content collection | command | Timer [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457) |
| UC-DAS-23 | Run external source content collection on a timer | command | Timer [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492) |
| UC-DAS-24 | Run scheduled external source content collection | command | Timer [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549) |
| UC-DAS-25 | Run scheduled external source collection | command | Timer [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575) |
| UC-DAS-26 | Run periodic external source collection admission | command | Timer [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514) |
| UC-DAS-27 | Run periodic external source collection admission | command | Timer [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356) |
| UC-DAS-28 | Run scheduled external source collection | command | Timer [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302) |
| UC-DAS-29 | Run the timed source calculation | command | Timer [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) |

### UC-DAS-05: Clean up collected document content

#### Summary

- Id: UC-DAS-05 [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Goal: Remove collected document content that is no longer needed, based on a cleanup request sent by a message producer. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Actors: Message producer [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Trigger: document.cleanup.requested [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Confidence: confirmed [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Main Flow

1. The message producer sends a document cleanup request, and the system receives it to start cleaning up the affected documents. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-06: document.version.ready

#### Summary

- Id: UC-DAS-06 [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Goal: The system receives a message on document.version.ready. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Actors: Message producer [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Trigger: document.version.ready [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Confidence: confirmed [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Main Flow

1. The system receives a message on document.version.ready. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-07: Process external source crawl requests

#### Summary

- Id: UC-DAS-07 [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)
- Goal: Collect external source content when a crawl request is received. [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)
- Actors: Message producer [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)
- Trigger: connector.crawl.requested [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)
- Confidence: confirmed [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)

#### Main Flow

1. The message producer sends a crawl request, and the consumer receives it to start the external source crawl. [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-08: Consume uploaded document file notification

#### Summary

- Id: UC-DAS-08 [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)
- Goal: Receive the notice that a document file was uploaded so the system can take it up for processing. [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)
- Actors: Message producer [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)
- Trigger: document.file.uploaded [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)
- Confidence: confirmed [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)

#### Main Flow

1. The message producer sends a notice that a document file was uploaded, and the consumer receives it. [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-09: Normalize collected external source material

#### Summary

- Id: UC-DAS-09 [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)
- Goal: Turn collected external source material into normalized documents that the workspace can use. [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)
- Actors: Message producer [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)
- Trigger: ingestion.normalize.requested [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)
- Confidence: confirmed [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)

#### Main Flow

1. The message producer sends a normalization request for collected source material to start processing. [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-10: Process ingestion staging requests

#### Summary

- Id: UC-DAS-10 [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)
- Goal: Ensure that each ingestion staging request sent by a message producer is received and handled by the consumer. [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)
- Actors: Message producer [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)
- Trigger: ingestion.stage.requested [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)
- Confidence: confirmed [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)

#### Main Flow

1. The message producer sends an ingestion staging request, and the consumer receives it and processes it. [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-11: Consume source purge coverage messages

#### Summary

- Id: UC-DAS-11 [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)
- Goal: Process the source purge coverage message sent by the message producer so the source purge coverage state is recorded. [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)
- Actors: Message producer [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)
- Trigger: source.purge.coverage [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)
- Confidence: confirmed [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)

#### Main Flow

1. The message producer sends a source purge coverage message, which this use case consumes. [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-12: Track source purge progress

#### Summary

- Id: UC-DAS-12 [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)
- Goal: The system receives a message on source.purge.progressed. [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)
- Actors: Message producer [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)
- Trigger: source.purge.progressed [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)
- Confidence: confirmed [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)

#### Main Flow

1. The message producer receives the notice that a source purge has progressed and processes it as a consumer. [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-13: Purge requested source data

#### Summary

- Id: UC-DAS-13 [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)
- Goal: Remove a data source's collected content when a purge is requested. [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)
- Actors: Message producer [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)
- Trigger: source.purge.requested [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)
- Confidence: confirmed [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)

#### Main Flow

1. The message producer sends a source purge request message, which this flow consumes. [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-01: Check service health

#### Summary

- Id: UC-DAS-01 [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Goal: External client calls GET /health. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Actors: External client [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Trigger: GET /health [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Confidence: confirmed [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Main Flow

1. External client calls GET /health. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-14: Check service health

#### Summary

- Id: UC-DAS-14 [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Goal: An external client checks whether the service is healthy. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Actors: External client [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Trigger: GET /health [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Confidence: confirmed [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Main Flow

1. The external client requests the service's health endpoint. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-16: GET /n8n/workflows/{source_id}/activation

#### Summary

- Id: UC-DAS-16 [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)
- Goal: External client calls GET /n8n/workflows/{source_id}/activation. [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)
- Actors: External client [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)
- Trigger: GET /n8n/workflows/{source_id}/activation [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)
- Confidence: confirmed [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)

#### Main Flow

1. External client calls GET /n8n/workflows/{source_id}/activation. [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-02: Collect external REST source content

#### Summary

- Id: UC-DAS-02 [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)
- Goal: Let an external client request collection of content from a REST data source. [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)
- Actors: External client [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)
- Trigger: POST bbd-collect-rest [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)
- Confidence: confirmed [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)

#### Main Flow

1. The external client submits a request to collect content from a REST data source. [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-15: Submit a rest sample request for an external source

#### Summary

- Id: UC-DAS-15 [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)
- Goal: An external client requests a rest sample from an external workflow source so that its data can be collected. [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)
- Actors: External client [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)
- Trigger: POST /n8n/workflows/{source_id}/rest-sample [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)
- Confidence: confirmed [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)

#### Main Flow

1. The External client submits a rest sample request for the identified external workflow source. [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-30: Validate an external workflow source

#### Summary

- Id: UC-DAS-30 [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)
- Goal: An external client checks that a workflow linked to a data source is valid before it is used for collection. [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)
- Actors: External client [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)
- Trigger: POST /n8n/workflows/{source_id}/validate [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)
- Confidence: confirmed [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)

#### Main Flow

1. The external client submits a request to validate the workflow for a specified data source. [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-03: Run scheduled external source collection

#### Summary

- Id: UC-DAS-03 [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)
- Goal: Collect external source content on a recurring timer so that new material is gathered without manual action. [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)
- Actors: Timer [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)
- Trigger: every 15 minutes [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)
- Confidence: confirmed [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)

#### Main Flow

1. The Timer starts the scheduled source collection job on the schedule labelled every 15 minutes and every 30 minutes. [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-17: Run periodic external source collection every 600000 ms

#### Summary

- Id: UC-DAS-17 [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)
- Goal: Keep external source content collected on a regular schedule without manual action. [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)
- Actors: Timer [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)
- Trigger: every 600000 ms [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)
- Confidence: confirmed [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)

#### Main Flow

1. The timer starts the collection job every 600000 ms. [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-18: Run periodic external source collection every 300000 ms

#### Summary

- Id: UC-DAS-18 [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)
- Goal: The system runs the scheduled job (every 300000 ms). [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)
- Actors: Timer [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)
- Trigger: every 300000 ms [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)
- Confidence: confirmed [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)

#### Main Flow

1. The Timer starts the collection job every 300000 ms. [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-19: Run periodic external source collection

#### Summary

- Id: UC-DAS-19 [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)
- Goal: Collect and admit external source content on a recurring schedule so that new material becomes available without manual action. [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)
- Actors: Timer [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)
- Trigger: every 600000 ms [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)
- Confidence: confirmed [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)

#### Main Flow

1. The Timer starts the collection job every 600000 ms. [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-20: Run scheduled external source collection

#### Summary

- Id: UC-DAS-20 [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)
- Goal: The system runs the scheduled job (every 300000 ms). [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)
- Actors: Timer [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)
- Trigger: every 300000 ms [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)
- Confidence: confirmed [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)

#### Main Flow

1. The Timer starts the scheduled job every 300000 ms. [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-04: Run periodic external content collection

#### Summary

- Id: UC-DAS-04 [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)
- Goal: The system runs the scheduled job (every 30 minutes). [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)
- Actors: Timer [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)
- Trigger: every 30 minutes [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)
- Confidence: confirmed [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)

#### Main Flow

1. The timer starts a scheduled collection pass every 30 minutes. [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-21: Run scheduled external source collection

#### Summary

- Id: UC-DAS-21 [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)
- Goal: Keep external source content collected on a regular schedule without manual action. [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)
- Actors: Timer [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)
- Trigger: every 15 minutes [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)
- Confidence: confirmed [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)

#### Main Flow

1. The timer starts a scheduled collection job every 15 minutes. [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-22: Run periodic external source content collection

#### Summary

- Id: UC-DAS-22 [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)
- Goal: The system runs the scheduled job (every 120000 ms). [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)
- Actors: Timer [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)
- Trigger: every 120000 ms [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)
- Confidence: confirmed [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)

#### Main Flow

1. The timer starts a scheduled job every 120000 ms that runs the crawl and collection admission for external sources. [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-23: Run external source content collection on a timer

#### Summary

- Id: UC-DAS-23 [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)
- Goal: Keep external source content collected on a recurring schedule without manual action. [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)
- Actors: Timer [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)
- Trigger: every 3600000 ms [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)
- Confidence: confirmed [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)

#### Main Flow

1. The timer fires every 3600000 ms and starts the scheduled external source content collection job. [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-24: Run scheduled external source content collection

#### Summary

- Id: UC-DAS-24 [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)
- Goal: Keep external source content collected on a regular schedule without manual intervention. [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)
- Actors: Timer [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)
- Trigger: every 3600000 ms [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)
- Confidence: confirmed [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)

#### Main Flow

1. The Timer starts the scheduled job every 3600000 ms. [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-25: Run scheduled external source collection

#### Summary

- Id: UC-DAS-25 [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)
- Goal: Keep external source content collected on a recurring schedule without manual action. [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)
- Actors: Timer [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)
- Trigger: every 1800000 ms [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)
- Confidence: confirmed [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)

#### Main Flow

1. The Timer starts the job every 1800000 ms. [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-26: Run periodic external source collection admission

#### Summary

- Id: UC-DAS-26 [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)
- Goal: The system runs the scheduled job (every 600000 ms). [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)
- Actors: Timer [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)
- Trigger: every 600000 ms [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)
- Confidence: confirmed [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)

#### Main Flow

1. The timer starts the scheduled job every 600000 ms. [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-27: Run periodic external source collection admission

#### Summary

- Id: UC-DAS-27 [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)
- Goal: The system runs the scheduled job (every 900000 ms). [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)
- Actors: Timer [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)
- Trigger: every 900000 ms [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)
- Confidence: confirmed [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)

#### Main Flow

1. The timer starts the recurring collection job every 900000 ms. [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-28: Run scheduled external source collection

#### Summary

- Id: UC-DAS-28 [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)
- Goal: Keep external source content collected on a recurring schedule. [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)
- Actors: Timer [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)
- Trigger: every 120000 ms [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)
- Confidence: confirmed [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)

#### Main Flow

1. The timer starts a collection job every 120000 ms. [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-29: Run the timed source calculation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS-29 [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
- Goal: The system recalculates source y. [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
- Actors: Timer [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
- Trigger: every 600000 ms while visible [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
- Confidence: inferred [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)

#### Main Flow

1. The timer starts the job every 600000 ms while the screen is visible. [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
2. The system checks that the source matches the required format and that the milestone is at most 500 characters long. [components/rich-answer.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/components/rich-answer.tsx#L116-L116) [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
3. The system checks that the request does not break this rule: Canvas unavailable. [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)
4. The system calculates the target from the source y value. [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Canvas unavailable". [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)

#### Business Rules

- BR-GEN-3620: The condition of this rule could not be worded in business terms. [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)
- BR-GEN-599: Image src must match the required format [components/rich-answer.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/components/rich-answer.tsx#L116-L116)
- BR-GEN-788: Rejected with "Canvas unavailable" when the 2D canvas context for the source or for the target is missing [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)
- BR-GOA-28: New milestone must be at most 500 characters long [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)

#### Test Scenarios

- [Test Scenarios: External Source Content Collection](fn-tests--cap-d5724cc0) [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)



## Rules

The business rules of this feature are listed in [Business Rules: External Source Content Collection](fn-rules--cap-d5724cc0) [api/main.py:74-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L74-L77) [api/main.py:70-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L70-L73).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-2 | Which business capability do the labels of cap-d5724cc0 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-DAS-05 | — [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-06 | — [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-07 | — [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75) |
| UC-DAS-08 | — [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63) |
| UC-DAS-09 | — [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81) |
| UC-DAS-10 | — [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69) |
| UC-DAS-11 | — [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58) |
| UC-DAS-12 | — [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52) |
| UC-DAS-13 | — [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46) |
| UC-DAS-01 | `BearerGuard.__call__` [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-14 | `create_app.health` [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-16 | `get_activation` [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) |
| UC-DAS-02 | `Manual collection` [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5) [workflows/provider-fetch.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L5-L5) [workflows/mcp.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/mcp.json#L5-L5) [workflows/github.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L5-L5) [workflows/rss.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L5-L5) |
| UC-DAS-15 | `fetch_rest_sample` [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309) |
| UC-DAS-30 | `validate_configuration` [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964) |
| UC-DAS-03 | `Request collection admission` [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) |
| UC-DAS-17 | — [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396) |
| UC-DAS-18 | — [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252) |
| UC-DAS-19 | — [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431) |
| UC-DAS-20 | — [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335) |
| UC-DAS-04 | `Schedule` [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4) |
| UC-DAS-21 | — [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) |
| UC-DAS-22 | — [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457) |
| UC-DAS-23 | — [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492) |
| UC-DAS-24 | — [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549) |
| UC-DAS-25 | — [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575) |
| UC-DAS-26 | — [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514) |
| UC-DAS-27 | — [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356) |
| UC-DAS-28 | — [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302) |
| UC-DAS-29 | `useWeatherRaster` [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) |
