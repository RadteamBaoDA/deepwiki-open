# Test Scenarios: External Source Content Collection

> Coverage is estimated from test names.

## UC-DAS-05: Clean up collected document content

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-05-01 | document.cleanup.requested: main flow [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) | the postconditions hold | — |

## UC-DAS-06: document.version.ready

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-06-01 | document.version.ready: main flow [documents/descriptor.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/descriptor.py#L53-L53) | the postconditions hold | — |

## UC-DAS-07: Process external source crawl requests

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-07-01 | connector.crawl.requested: main flow [ingestion/descriptor.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L70-L75) | the postconditions hold | — |

## UC-DAS-08: Consume uploaded document file notification

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-08-01 | document.file.uploaded: main flow [ingestion/descriptor.py:58-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L58-L63) | the postconditions hold | — |

## UC-DAS-09: Normalize collected external source material

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-09-01 | ingestion.normalize.requested: main flow [ingestion/descriptor.py:76-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L76-L81) | the postconditions hold | — |

## UC-DAS-10: Process ingestion staging requests

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-10-01 | ingestion.stage.requested: main flow [ingestion/descriptor.py:64-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L64-L69) | the postconditions hold | — |

## UC-DAS-11: Consume source purge coverage messages

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-11-01 | source.purge.coverage: main flow [sources/descriptor.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L58-L58) | the postconditions hold | — |

## UC-DAS-12: Track source purge progress

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-12-01 | source.purge.progressed: main flow [sources/descriptor.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L52-L52) | the postconditions hold | — |

## UC-DAS-13: Purge requested source data

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-13-01 | source.purge.requested: main flow [sources/descriptor.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L46-L46) | the postconditions hold | — |

## UC-DAS-01: Check service health

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-01-01 | GET /health: main flow [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) | the postconditions hold | — |

## UC-DAS-14: Check service health

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-14-01 | GET /health: main flow [api/main.py:333-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py#L333-L334) | the postconditions hold | — |

## UC-DAS-16: GET /n8n/workflows/{source_id}/activation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-16-01 | GET /n8n/workflows/{source_id}/activation: main flow [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) | the postconditions hold | — |

## UC-DAS-02: Collect external REST source content

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-02-01 | POST bbd-collect-rest: main flow [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5) | the postconditions hold | — |

## UC-DAS-15: Submit a rest sample request for an external source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-15-01 | POST /n8n/workflows/{source_id}/rest-sample: main flow [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309) | the postconditions hold | — |

## UC-DAS-30: Validate an external workflow source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-30-01 | POST /n8n/workflows/{source_id}/validate: main flow [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964) | the postconditions hold | — |

## UC-DAS-03: Run scheduled external source collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-03-01 | every 15 minutes: main flow [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) | the postconditions hold | — |

## UC-DAS-17: Run periodic external source collection every 600000 ms

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-17-01 | every 600000 ms: main flow [live-feed/sources.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L396-L396) | the postconditions hold | — |

## UC-DAS-18: Run periodic external source collection every 300000 ms

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-18-01 | every 300000 ms: main flow [live-feed/sources.ts:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L252-L252) | the postconditions hold | — |

## UC-DAS-19: Run periodic external source collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-19-01 | every 600000 ms: main flow [live-feed/sources.ts:431-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L431-L431) | the postconditions hold | — |

## UC-DAS-20: Run scheduled external source collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-20-01 | every 300000 ms: main flow [live-feed/sources.ts:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L335-L335) | the postconditions hold | — |

## UC-DAS-04: Run periodic external content collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-04-01 | every 30 minutes: main flow [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4) | the postconditions hold | — |

## UC-DAS-21: Run scheduled external source collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-21-01 | every 15 minutes: main flow [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) | the postconditions hold | — |

## UC-DAS-22: Run periodic external source content collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-22-01 | every 120000 ms: main flow [live-feed/sources.ts:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L457-L457) | the postconditions hold | — |

## UC-DAS-23: Run external source content collection on a timer

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-23-01 | every 3600000 ms: main flow [live-feed/sources.ts:492-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L492-L492) | the postconditions hold | — |

## UC-DAS-24: Run scheduled external source content collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-24-01 | every 3600000 ms: main flow [live-feed/sources.ts:549-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L549-L549) | the postconditions hold | — |

## UC-DAS-25: Run scheduled external source collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-25-01 | every 1800000 ms: main flow [live-feed/sources.ts:575-575](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L575-L575) | the postconditions hold | — |

## UC-DAS-26: Run periodic external source collection admission

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-26-01 | every 600000 ms: main flow [live-feed/sources.ts:514-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L514-L514) | the postconditions hold | — |

## UC-DAS-27: Run periodic external source collection admission

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-27-01 | every 900000 ms: main flow [live-feed/sources.ts:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L356-L356) | the postconditions hold | — |

## UC-DAS-28: Run scheduled external source collection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-28-01 | every 120000 ms: main flow [live-feed/sources.ts:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-feed/sources.ts#L302-L302) | the postconditions hold | — |

## UC-DAS-29: Run the timed source calculation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS-29-01 | every 600000 ms while visible: main flow [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) | the postconditions hold | — |
| TS-UC-DAS-29-02 | Exception E1: guard [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) | Canvas unavailable; no data changed | — |
| TS-UC-DAS-29-03 | Boundary values of New milestone [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of New milestone

| Value | Result |
|---|---|
| 500 | accepted [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) |
| 501 | rejected [gadgets/weather-raster.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L79-L79) |

