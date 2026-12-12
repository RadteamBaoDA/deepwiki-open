# Scheduled and Manual Content Collection

## What It Is For

**Manual collection** lets a user start a collection run at any time through several channels: REST, URL, provider, and RSS. **External clients** can submit a data collection request to begin a run, so other systems can trigger collection in the same way. [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5) **Recurring timer jobs** keep scheduled work moving on its set interval, so content stays current without manual action. [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) **Configuration controls the work.** Request and schedule settings determine how each collection request is formed and when it is timed. In business terms, the feature reduces manual effort by keeping collected content up to date on a predictable rhythm, while still allowing staff to collect something immediately when needed. [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)

## Who Uses It

- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-NNX-01 | Submit REST data collection request | command | External client [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5) |
| UC-NNX-02 | Run the recurring timer job | command | Timer [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) |
| UC-NNX-03 | Run the 30-minute timer job | command | Timer [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4) |
| UC-NNX-04 | Run the recurring 15-minute timer job | command | Timer [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) |

### UC-NNX-01: Submit REST data collection request

#### Summary

- Id: UC-NNX-01 [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)
- Goal: External client calls ['POST /bbd-collect-github-__SOURCE_ID__', 'POST /bbd-collect-mcp', 'POST bbd-collect-provider', 'POST bbd-collect-rest', 'POST bbd-collect-rss', 'POST bbd-collect-url']. [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)
- Actors: External client [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)
- Trigger: POST bbd-collect-rest [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)
- Confidence: confirmed [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)

#### Main Flow

1. The external client sends a REST data collection request to Umwelt-OS. [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)

#### Test Scenarios

- [Test Scenarios: Scheduled and Manual Content Collection](fn-tests--cap-8289cedb) [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5)


> Coverage: the analysed code path for this use case is incomplete.


### UC-NNX-02: Run the recurring timer job

#### Summary

- Id: UC-NNX-02 [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)
- Goal: Start the scheduled job on the timer's recurring interval so that its work runs without manual action. [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)
- Actors: Timer [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)
- Trigger: every 15 minutes [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)
- Confidence: confirmed [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)

#### Main Flow

1. The Timer starts the job on its recurring interval, given as every 15 minutes or every 30 minutes. [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)

#### Test Scenarios

- [Test Scenarios: Scheduled and Manual Content Collection](fn-tests--cap-8289cedb) [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4)


> Coverage: the analysed code path for this use case is incomplete.


### UC-NNX-03: Run the 30-minute timer job

#### Summary

- Id: UC-NNX-03 [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)
- Goal: The system runs the scheduled job (every 30 minutes). [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)
- Actors: Timer [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)
- Trigger: every 30 minutes [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)
- Confidence: confirmed [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)

#### Main Flow

1. The timer starts the scheduled job every 30 minutes. [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)

#### Test Scenarios

- [Test Scenarios: Scheduled and Manual Content Collection](fn-tests--cap-8289cedb) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4)


> Coverage: the analysed code path for this use case is incomplete.


### UC-NNX-04: Run the recurring 15-minute timer job

#### Summary

- Id: UC-NNX-04 [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)
- Goal: Run a background job automatically every 15 minutes so that scheduled work is performed without manual action. [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)
- Actors: Timer [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)
- Trigger: every 15 minutes [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)
- Confidence: confirmed [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)

#### Main Flow

1. The timer starts the scheduled job every 15 minutes. [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)

#### Test Scenarios

- [Test Scenarios: Scheduled and Manual Content Collection](fn-tests--cap-8289cedb) [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4)


> Coverage: the analysed code path for this use case is incomplete.


## Traceability

| Use case | Code |
|---|---|
| UC-NNX-01 | `Manual collection` [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5) [workflows/provider-fetch.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L5-L5) [workflows/mcp.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/mcp.json#L5-L5) [workflows/github.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L5-L5) [workflows/rss.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L5-L5) |
| UC-NNX-02 | `Request collection admission` [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) |
| UC-NNX-03 | `Schedule` [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4) |
| UC-NNX-04 | — [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) |
