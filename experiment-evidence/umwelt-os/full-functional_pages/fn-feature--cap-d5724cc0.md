# Document Ingestion and Source Data Management

## What It Is For

The capability summary is blank, so this description draws on the related use cases. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) When a new document file is uploaded to the workspace, the system starts ingestion. [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63) The document then moves through its ingestion stages in turn until it is ready for use. [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69) Newly ingested source data is normalized so that information from different origins can be used consistently. [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81) When a document is ready, the system signals this so that other parts of the product can rely on it. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) Owners can also have external sources collected read-only, and the collected material is handled as source data. [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75) When a source is no longer wanted, its stored data can be removed, and the system keeps an up-to-date record of how far that removal has progressed and what it covers. [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58) [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52) Document data that is no longer needed is removed when a cleanup request is received. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) A scheduled maintenance job runs on a fixed timer to keep document and source processing moving so that work does not stall. [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)

## Who Uses It

- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-DAS-02 | Process document cleanup requests | command | Message producer [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-03 | document.version.ready | command | Message producer [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-04 | Process requested external data source crawls | command | Message producer [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75) |
| UC-DAS-05 | Ingest uploaded document files | command | Message producer [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63) |
| UC-DAS-06 | Normalize ingested source data | command | Message producer [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81) |
| UC-DAS-07 | Process ingestion stage requests | command | Message producer [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69) |
| UC-DAS-08 | Consume source purge coverage messages | command | Message producer [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58) |
| UC-DAS-09 | Consume source purge progress updates | command | Message producer [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52) |
| UC-DAS-10 | Purge source data on purge request | command | Message producer [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46) |
| UC-DAS-01 | GET /health | command | External client [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-11 | Check service health | command | External client [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-12 | Run periodic source data maintenance | command | Timer [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396) |
| UC-DAS-13 | Run periodic source data management job | command | Timer [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252) |
| UC-DAS-14 | Run the periodic source data job | command | Timer [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431) |
| UC-DAS-15 | Run scheduled document ingestion and source data management | command | Timer [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335) |
| UC-DAS-16 | Run periodic document source maintenance | command | Timer [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457) |
| UC-DAS-17 | Run the timed source data management job | command | Timer [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492) |
| UC-DAS-18 | Run the scheduled document ingestion and source data management job | command | Timer [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549) |
| UC-DAS-19 | Run recurring document source refresh job | command | Timer [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575) |
| UC-DAS-20 | Run recurring source data management job | command | Timer [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514) |
| UC-DAS-21 | Run the scheduled source data management job every 900000 ms | command | Timer [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356) |
| UC-DAS-22 | Trigger periodic timer job | command | Timer [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302) |
| UC-DAS-23 | Refresh visible dashboard data periodically | command | Timer [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) |

### UC-DAS-02: Process document cleanup requests

#### Summary

- Id: UC-DAS-02 [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Goal: Remove document data that is no longer needed when a cleanup request is received. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Actors: Message producer [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Trigger: document.cleanup.requested [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Confidence: confirmed [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Main Flow

1. The message producer sends a document cleanup request for the system to consume. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-03: document.version.ready

#### Summary

- Id: UC-DAS-03 [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Goal: The system receives a message on document.version.ready. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Actors: Message producer [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Trigger: document.version.ready [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)
- Confidence: confirmed [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Main Flow

1. The system receives a message on document.version.ready. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-04: Process requested external data source crawls

#### Summary

- Id: UC-DAS-04 [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)
- Goal: Collect read-only data from an external source when a crawl request is received. [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)
- Actors: Message producer [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)
- Trigger: connector.crawl.requested [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)
- Confidence: confirmed [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)

#### Main Flow

1. The message producer sends a request to crawl an external data source, which the platform receives and processes. [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-05: Ingest uploaded document files

#### Summary

- Id: UC-DAS-05 [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)
- Goal: Start document ingestion when a new document file has been uploaded to the workspace. [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)
- Actors: Message producer [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)
- Trigger: document.file.uploaded [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)
- Confidence: confirmed [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)

#### Main Flow

1. The message producer sends a notice that a document file has been uploaded, and the system accepts it to start document ingestion. [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-06: Normalize ingested source data

#### Summary

- Id: UC-DAS-06 [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)
- Goal: Ensure newly ingested source data is normalized when a normalization request is received. [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)
- Actors: Message producer [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)
- Trigger: ingestion.normalize.requested [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)
- Confidence: confirmed [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)

#### Main Flow

1. The message producer handles the request to normalize newly ingested data. [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-07: Process ingestion stage requests

#### Summary

- Id: UC-DAS-07 [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)
- Goal: Advance a document through its ingestion stage when a stage request message arrives from a message producer. [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)
- Actors: Message producer [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)
- Trigger: ingestion.stage.requested [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)
- Confidence: confirmed [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)

#### Main Flow

1. The message producer sends an ingestion stage request, which the system receives as a consumer and processes as the use case's trigger. [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-08: Consume source purge coverage messages

#### Summary

- Id: UC-DAS-08 [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)
- Goal: Process source purge coverage messages sent by the message producer so that source purge coverage is recorded. [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)
- Actors: Message producer [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)
- Trigger: source.purge.coverage [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)
- Confidence: confirmed [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)

#### Main Flow

1. The message producer sends a source purge coverage message, which the system consumes. [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-09: Consume source purge progress updates

#### Summary

- Id: UC-DAS-09 [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)
- Goal: Keep the system's record of a source purge current as progress is reported by a message producer. [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)
- Actors: Message producer [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)
- Trigger: source.purge.progressed [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)
- Confidence: confirmed [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)

#### Main Flow

1. The message producer sends a source purge progress update, which the system receives and processes. [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-10: Purge source data on purge request

#### Summary

- Id: UC-DAS-10 [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)
- Goal: Remove a source's stored data when a purge is requested by a message producer. [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)
- Actors: Message producer [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)
- Trigger: source.purge.requested [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)
- Confidence: confirmed [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)

#### Main Flow

1. The message producer sends a purge request for a source, and the system receives it as a consumer to start purging that source's data. [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-01: GET /health

#### Summary

- Id: UC-DAS-01 [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Goal: External client calls GET /health. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Actors: External client [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Trigger: GET /health [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Confidence: confirmed [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Main Flow

1. The external client requests the system health check. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-11: Check service health

#### Summary

- Id: UC-DAS-11 [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Goal: External client calls GET /health. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Actors: External client [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Trigger: GET /health [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)
- Confidence: confirmed [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Main Flow

1. The external client requests the service's health check endpoint to confirm the service is available. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-12: Run periodic source data maintenance

#### Summary

- Id: UC-DAS-12 [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)
- Goal: Keep document and source data processing moving by triggering the maintenance job on a fixed timer. [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)
- Actors: Timer [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)
- Trigger: every 600000 ms [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)
- Confidence: confirmed [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)

#### Main Flow

1. The Timer starts the scheduled job every 600000 ms. [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-13: Run periodic source data management job

#### Summary

- Id: UC-DAS-13 [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)
- Goal: Keep document and source data under management by starting the source data job on a fixed timer. [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)
- Actors: Timer [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)
- Trigger: every 300000 ms [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)
- Confidence: confirmed [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)

#### Main Flow

1. The timer starts the source data management job every 300000 ms. [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-14: Run the periodic source data job

#### Summary

- Id: UC-DAS-14 [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)
- Goal: The system runs the scheduled job (every 600000 ms). [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)
- Actors: Timer [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)
- Trigger: every 600000 ms [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)
- Confidence: confirmed [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)

#### Main Flow

1. The timer starts the job every 600000 ms. [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-15: Run scheduled document ingestion and source data management

#### Summary

- Id: UC-DAS-15 [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)
- Goal: The system runs the scheduled job (every 300000 ms). [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)
- Actors: Timer [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)
- Trigger: every 300000 ms [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)
- Confidence: confirmed [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)

#### Main Flow

1. The timer starts the scheduled job every 300000 ms. [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-16: Run periodic document source maintenance

#### Summary

- Id: UC-DAS-16 [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)
- Goal: The system runs the scheduled job (every 120000 ms). [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)
- Actors: Timer [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)
- Trigger: every 120000 ms [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)
- Confidence: confirmed [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)

#### Main Flow

1. The timer starts the recurring job every 120000 ms. [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-17: Run the timed source data management job

#### Summary

- Id: UC-DAS-17 [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)
- Goal: The system runs the scheduled job (every 3600000 ms). [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)
- Actors: Timer [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)
- Trigger: every 3600000 ms [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)
- Confidence: confirmed [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)

#### Main Flow

1. The Timer starts the job every 3600000 ms. [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-18: Run the scheduled document ingestion and source data management job

#### Summary

- Id: UC-DAS-18 [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)
- Goal: The system runs the scheduled job (every 3600000 ms). [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)
- Actors: Timer [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)
- Trigger: every 3600000 ms [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)
- Confidence: confirmed [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)

#### Main Flow

1. The Timer starts the job every 3600000 ms. [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-19: Run recurring document source refresh job

#### Summary

- Id: UC-DAS-19 [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)
- Goal: The system runs the scheduled job (every 1800000 ms). [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)
- Actors: Timer [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)
- Trigger: every 1800000 ms [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)
- Confidence: confirmed [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)

#### Main Flow

1. The timer triggers the scheduled job every 1800000 ms. [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-20: Run recurring source data management job

#### Summary

- Id: UC-DAS-20 [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)
- Goal: A timer runs the document and source data management job at a fixed interval so that source data stays maintained without manual action. [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)
- Actors: Timer [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)
- Trigger: every 600000 ms [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)
- Confidence: confirmed [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)

#### Main Flow

1. The Timer starts the job every 600000 ms. [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-21: Run the scheduled source data management job every 900000 ms

#### Summary

- Id: UC-DAS-21 [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)
- Goal: The system runs the scheduled job (every 900000 ms). [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)
- Actors: Timer [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)
- Trigger: every 900000 ms [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)
- Confidence: confirmed [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)

#### Main Flow

1. The timer starts the scheduled source data management job every 900000 ms. [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-22: Trigger periodic timer job

#### Summary

- Id: UC-DAS-22 [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)
- Goal: A timer runs a recurring background job at a fixed interval of every 120000 ms. [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)
- Actors: Timer [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)
- Trigger: every 120000 ms [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)
- Confidence: confirmed [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)

#### Main Flow

1. The timer starts the job every 120000 ms. [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-23: Refresh visible dashboard data periodically

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DAS-23 [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
- Goal: The system calculates source y ((1 - Math.asinh(Math.tan(radians)) / Math.PI) * 256). [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
- Actors: Timer [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
- Trigger: every 600000 ms while visible [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
- Confidence: inferred [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)

#### Main Flow

1. The timer starts a job every 600000 ms while the page is visible. [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
2. The system validates that Src matches the required format and that Milestone is at most 500 characters long. [components/rich-answer.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/components/rich-answer.tsx#L116-L116) [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
3. The system checks that the request does not break this rule: Canvas unavailable. [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)
4. The system calculates the source y position with the Web Mercator formula, scaling the result to 256 units. [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Canvas unavailable". [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)

#### Business Rules

- BR-GEN-3624: The condition of this rule could not be worded in business terms. [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)
- BR-GEN-397: New milestone must be at most 500 characters long [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
- BR-GEN-608: Src must match the required format [components/rich-answer.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/components/rich-answer.tsx#L116-L116)
- BR-GEN-787: Rejected with "Canvas unavailable" when either the source or the target is missing, with the unavailable state applying [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Data Management](fn-tests--cap-d5724cc0) [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)



## Rules

The business rules of this feature are listed in [Business Rules: Document Ingestion and Source Data Management](fn-rules--cap-d5724cc0) [dashboard/widget-registry.tsx:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/widget-registry.tsx#L179-L179) [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-3 | Which business capability do the labels of cap-d5724cc0 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-DAS-02 | — [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-03 | — [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-04 | — [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75) |
| UC-DAS-05 | — [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63) |
| UC-DAS-06 | — [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81) |
| UC-DAS-07 | — [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69) |
| UC-DAS-08 | — [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58) |
| UC-DAS-09 | — [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52) |
| UC-DAS-10 | — [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46) |
| UC-DAS-01 | `BearerGuard.__call__` [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-11 | `create_app.health` [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-12 | — [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396) |
| UC-DAS-13 | — [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252) |
| UC-DAS-14 | — [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431) |
| UC-DAS-15 | — [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335) |
| UC-DAS-16 | — [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457) |
| UC-DAS-17 | — [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492) |
| UC-DAS-18 | — [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549) |
| UC-DAS-19 | — [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575) |
| UC-DAS-20 | — [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514) |
| UC-DAS-21 | — [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356) |
| UC-DAS-22 | — [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302) |
| UC-DAS-23 | `useWeatherRaster` [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) |
