# Data Ingestion and Dashboard Gadgets

## What It Is For

The data ingestion part of the platform brings information from outside sources and uploaded files into a workspace so that it can be used. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) Collection can begin when a collection request is handed off for a workspace. [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)

```mermaid
flowchart LR
  u1["Process document cleanup requests"]
  a1("Message producer")
  u2["document.version.ready"]
  u3["Dispatch connector crawl requests"]
  u4["Process uploaded document file"]
  u5["Normalize ingested data on request"]
  u6["Process ingestion staging requests"]
  u7["Consume source purge coverage notices"]
  u8["Record source purge progress updates"]
  u9["Process source purge requests"]
  u10["Check system health"]
  a2("External client")
  u11["GET /health"]
  u12["GET /n8n/workflows/ source_id /activati…"]
  a1 --> u1
  a1 --> u2
  a1 --> u3
  a1 --> u4
  a1 --> u5
  a1 --> u6
  a1 --> u7
  a1 --> u8
  a1 --> u9
  a2 --> u10
  a2 --> u11
  a2 --> u12
```

[documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

> 18 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- Timer

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-DAS-05 | Process document cleanup requests | Remove document data that a message producer has asked the system to clean up. | document.cleanup.requested | below [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-06 | document.version.ready | The system receives a message on document.version.ready. | document.version.ready | below [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |
| UC-DAS-07 | Dispatch connector crawl requests | Hand off a connector crawl request so that external data collection can begin for a workspace. | connector.crawl.requested | below [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75) |
| UC-DAS-08 | Process uploaded document file | The system receives a message on document.file.uploaded. | document.file.uploaded | below [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63) |
| UC-DAS-09 | Normalize ingested data on request |  | ingestion.normalize.requested | below [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81) |
| UC-DAS-10 | Process ingestion staging requests | Advance admitted ingested content to its next processing stage once a staging request is received. | ingestion.stage.requested | below [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69) |
| UC-DAS-11 | Consume source purge coverage notices |  | source.purge.coverage | below [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58) |
| UC-DAS-12 | Record source purge progress updates | The system receives a message on source.purge.progressed. | source.purge.progressed | below [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52) |
| UC-DAS-13 | Process source purge requests | Accept a request to purge a data source so that its stored data can be removed. | source.purge.requested | below [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46) |
| UC-DAS-01 | Check system health | External client calls GET /health. | GET /health | below [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-14 | GET /health | External client calls GET /health. | GET /health | below [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |
| UC-DAS-16 | GET /n8n/workflows/{source_id}/activation | External client calls GET /n8n/workflows/{source_id}/activation. | GET /n8n/workflows/{source_id}/activation | below [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) |
| UC-DAS-02 | Request REST data collection |  | POST bbd-collect-rest | below [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5) |
| UC-DAS-15 | Request a REST sample from a data source | External client calls POST /n8n/workflows/{source_id}/rest-sample. | POST /n8n/workflows/{source_id}/rest-sample | below [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309) |
| UC-DAS-30 | Validate a source workflow | Confirm that a workflow linked to a data source is valid before it is used. | POST /n8n/workflows/{source_id}/validate | below [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964) |
| UC-DAS-03 | Dispatch scheduled data ingestion jobs | The system runs the scheduled job (['every 15 minutes', 'every 30 minutes']). | every 15 minutes | below [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) |
| UC-DAS-17 | Trigger recurring background job every 600000 ms | Run a recurring background job on a fixed interval of 600000 ms. | every 600000 ms | below [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396) |
| UC-DAS-18 | Run periodic ingestion job | The system runs the scheduled job (every 300000 ms). | every 300000 ms | below [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252) |
| UC-DAS-19 | Trigger scheduled job every 600000 ms | Run a recurring background job on a fixed timer so that work proceeds without manual action. | every 600000 ms | below [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431) |
| UC-DAS-20 | Run scheduled job every 300000 ms | The system runs the scheduled job (every 300000 ms). | every 300000 ms | below [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335) |
| UC-DAS-04 | Run scheduled data ingestion |  | every 30 minutes | below [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4) |
| UC-DAS-21 | Run the 15-minute scheduled job | Keep workspace data current by starting the scheduled job at a regular interval. | every 15 minutes | below [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) |
| UC-DAS-22 | Run a timed background job every 120000 ms | Run a recurring background job on a fixed timer so that its work is performed at regular intervals. | every 120000 ms | below [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457) |
| UC-DAS-23 | Run recurring timer job every 3600000 ms | Run a background job on a fixed recurring interval. | every 3600000 ms | below [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492) |
| UC-DAS-24 | Run scheduled job every 3600000 ms | Run a recurring background job on a fixed timer interval. | every 3600000 ms | below [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549) |
| UC-DAS-25 | Run recurring timer job every 1800000 ms | Run the timer-driven job at a fixed interval of every 1800000 ms. | every 1800000 ms | below [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575) |
| UC-DAS-26 | Run timer-triggered background job | Run a background job on a recurring timer interval. | every 600000 ms | below [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514) |
| UC-DAS-27 | Run recurring timer job | Start the scheduled background job on a fixed interval of every 900000 ms. | every 900000 ms | below [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356) |
| UC-DAS-28 | Run scheduled timer job | The system runs the scheduled job (every 120000 ms). | every 120000 ms | below [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302) |
| UC-DAS-29 | Compose map tiles on a timer | The system recalculates source y. | every 600000 ms while visible | below [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) |

### UC-DAS-05: Process document cleanup requests

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-05 | Remove document data that a message producer has asked the system to clean up. | Message producer | document.cleanup.requested | confirmed [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |

#### Main Flow

1. The message producer sends a document cleanup request, and the system receives it for processing. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-06: document.version.ready

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-06 | The system receives a message on document.version.ready. | Message producer | document.version.ready | confirmed [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) |

#### Main Flow

1. The system receives a message on document.version.ready. [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-07: Dispatch connector crawl requests

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-07 | Hand off a connector crawl request so that external data collection can begin for a workspace. | Message producer | connector.crawl.requested | confirmed [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75) |

#### Main Flow

1. The system receives a message on connector.crawl.requested. [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-08: Process uploaded document file

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-08 | The system receives a message on document.file.uploaded. | Message producer | document.file.uploaded | confirmed [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63) |

#### Main Flow

1. The message producer sends a notification that a document file has been uploaded, and the system consumes that notification. [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-09: Normalize ingested data on request

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-09 | Turn ingested source data into normalized records so it can move on to staging and document versioning. | Message producer | ingestion.normalize.requested | confirmed [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81) |

#### Main Flow

1. The message producer sends a normalization request, and the system receives it to normalize the ingested data. [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-10: Process ingestion staging requests

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-10 | Advance admitted ingested content to its next processing stage once a staging request is received. | Message producer | ingestion.stage.requested | confirmed [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69) |

#### Main Flow

1. The message producer sends a staging request, and the platform receives it to move the ingested content to its next processing stage. [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-11: Consume source purge coverage notices

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-11 | Receive source purge coverage notices from a message producer so that the purge coverage is recorded. | Message producer | source.purge.coverage | confirmed [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58) |

#### Main Flow

1. The message producer submits a source purge coverage notice, and the consumer receives it for processing. [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-12: Record source purge progress updates

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-12 | The system receives a message on source.purge.progressed. | Message producer | source.purge.progressed | confirmed [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52) |

#### Main Flow

1. The message producer sends a purge progress notification, which this consumer receives and records. [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-13: Process source purge requests

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-13 | Accept a request to purge a data source so that its stored data can be removed. | Message producer | source.purge.requested | confirmed [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46) |

#### Main Flow

1. The message producer submits a request to purge a data source, which the system receives for processing. [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-01: Check system health

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-01 | External client calls GET /health. | External client | GET /health | confirmed [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |

#### Main Flow

1. External client calls GET /health. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-14: GET /health

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-14 | External client calls GET /health. | External client | GET /health | confirmed [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) |

#### Main Flow

1. An external client requests the health endpoint to check whether the service is available. [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-16: GET /n8n/workflows/{source_id}/activation

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-16 | External client calls GET /n8n/workflows/{source_id}/activation. | External client | GET /n8n/workflows/{source_id}/activation | confirmed [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) |

#### Main Flow

1. An external client requests the activation state of the workflow linked to a specified data source. [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-02: Request REST data collection

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-02 | External client calls ['POST /bbd-collect-github-__SOURCE_ID__', 'POST /bbd-collect-mcp', 'POST bbd-collect-provider', 'POST bbd-collect-rest', 'POST bbd-collect-rss', 'POST bbd-collect-url']. | External client | POST bbd-collect-rest | confirmed [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5) |

#### Main Flow

1. An external client submits a request to start REST data collection for the workspace. [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-15: Request a REST sample from a data source

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-15 | External client calls POST /n8n/workflows/{source_id}/rest-sample. | External client | POST /n8n/workflows/{source_id}/rest-sample | confirmed [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309) |

#### Main Flow

1. An external client sends a request to take a REST sample from the identified data source. [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-30: Validate a source workflow

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-30 | Confirm that a workflow linked to a data source is valid before it is used. | External client | POST /n8n/workflows/{source_id}/validate | confirmed [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964) |

#### Main Flow

1. The external client requests validation of the workflow linked to the given data source. [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-03: Dispatch scheduled data ingestion jobs

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-03 | The system runs the scheduled job (['every 15 minutes', 'every 30 minutes']). | Timer | every 15 minutes | confirmed [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) |

#### Main Flow

1. The Timer starts the job every 15 minutes (the source also lists every 30 minutes). [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-17: Trigger recurring background job every 600000 ms

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-17 | Run a recurring background job on a fixed interval of 600000 ms. | Timer | every 600000 ms | confirmed [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396) |

#### Main Flow

1. The Timer starts the background job every 600000 ms. [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-18: Run periodic ingestion job

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-18 | The system runs the scheduled job (every 300000 ms). | Timer | every 300000 ms | confirmed [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252) |

#### Main Flow

1. The timer triggers the job every 300000 ms. [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-19: Trigger scheduled job every 600000 ms

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-19 | Run a recurring background job on a fixed timer so that work proceeds without manual action. | Timer | every 600000 ms | confirmed [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431) |

#### Main Flow

1. The timer fires every 600000 ms and starts the scheduled job. [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-20: Run scheduled job every 300000 ms

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-20 | The system runs the scheduled job (every 300000 ms). | Timer | every 300000 ms | confirmed [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335) |

#### Main Flow

1. The timer starts a background job every 300000 ms. [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-04: Run scheduled data ingestion

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-04 | Keep workspace data collection moving on a fixed 30-minute schedule so new source material is brought in regularly. | Timer | every 30 minutes | confirmed [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4) |

#### Main Flow

1. A timer fires every 30 minutes and starts a scheduled background job. [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-21: Run the 15-minute scheduled job

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-21 | Keep workspace data current by starting the scheduled job at a regular interval. | Timer | every 15 minutes | confirmed [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) |

#### Main Flow

1. The timer starts the scheduled job every 15 minutes. [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-22: Run a timed background job every 120000 ms

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-22 | Run a recurring background job on a fixed timer so that its work is performed at regular intervals. | Timer | every 120000 ms | confirmed [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457) |

#### Main Flow

1. The timer starts the background job every 120000 ms. [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-23: Run recurring timer job every 3600000 ms

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-23 | Run a background job on a fixed recurring interval. | Timer | every 3600000 ms | confirmed [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492) |

#### Main Flow

1. The timer fires every 3600000 ms and starts the job. [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-24: Run scheduled job every 3600000 ms

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-24 | Run a recurring background job on a fixed timer interval. | Timer | every 3600000 ms | confirmed [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549) |

#### Main Flow

1. The timer starts the job every 3600000 ms. [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-25: Run recurring timer job every 1800000 ms

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-25 | Run the timer-driven job at a fixed interval of every 1800000 ms. | Timer | every 1800000 ms | confirmed [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575) |

#### Main Flow

1. The timer fires every 1800000 ms and starts the job. [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-26: Run timer-triggered background job

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-26 | Run a background job on a recurring timer interval. | Timer | every 600000 ms | confirmed [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514) |

#### Main Flow

1. The timer triggers the scheduled job every 600000 ms. [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-27: Run recurring timer job

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-27 | Start the scheduled background job on a fixed interval of every 900000 ms. | Timer | every 900000 ms | confirmed [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356) |

#### Main Flow

1. The timer fires every 900000 ms and starts the scheduled job. [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-28: Run scheduled timer job

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-28 | The system runs the scheduled job (every 120000 ms). | Timer | every 120000 ms | confirmed [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302) |

#### Main Flow

1. The timer starts the scheduled job every 120000 ms. [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DAS-29: Compose map tiles on a timer

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DAS-29 | The system recalculates source y. | Timer | every 600000 ms while visible | inferred [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) |

```mermaid
sequenceDiagram
  participant a1 as Timer
  participant s1 as System
  a1->>s1: Compose map tiles on a timer
  s1->>s1: validates the request
  s1->>s1: checks source, target
  s1-->>a1: result
  break rejected
  s1-->>a1: Canvas unavailable
  end
```

[gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)

#### Main Flow

1. The timer starts the job every 600000 ms while the page is visible. [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)
2. The system validates the input so that Src must match the required format and Milestone must be at most 500 characters long. [components/rich-answer.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/components/rich-answer.tsx#L116-L116) [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85)
3. The system checks that the request does not break this rule: Canvas unavailable. [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32)
4. The system calculates the target from the source y. [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Canvas unavailable" when the drawing context for the source or the target canvas is unavailable [gadgets/weather-raster.ts:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L32-L32) | Canvas unavailable |  | [BR-GEN-793](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-4344](fn-rules--cap-gen), [BR-GEN-599](fn-rules--cap-gen), [BR-GEN-793](fn-rules--cap-gen), [BR-GOA-28](fn-rules--cap-3f0d8680) [gadgets/weather-raster.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L39-L39) [components/rich-answer.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/components/rich-answer.tsx#L116-L116)

#### Test Scenarios

- [Test Scenarios: Data Ingestion and Dashboard Gadgets](fn-tests--cap-d5724cc0) [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79)



## Rules

The business rules of this feature are listed in [Business Rules: Data Ingestion and Dashboard Gadgets](fn-rules--cap-d5724cc0): 3 validation [api/main.py:74-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L74-L77) [api/main.py:70-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L70-L73).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-1 | Which business capability do the labels of cap-d5724cc0 describe?  | open |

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
