# Test Scenarios: Scheduled and Manual Content Collection

> Coverage is estimated from test names.

## UC-NNX-01: Submit REST data collection request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-NNX-01-01 | POST bbd-collect-rest: main flow [workflows/rest.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L5-L5) [workflows/url.json:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/url.json#L5-L5) | the postconditions hold | — |

## UC-NNX-02: Run the recurring timer job

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-NNX-02-01 | every 15 minutes: main flow [workflows/provider-fetch.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/provider-fetch.json#L4-L4) [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) | the postconditions hold | — |

## UC-NNX-03: Run the 30-minute timer job

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-NNX-03-01 | every 30 minutes: main flow [workflows/github.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/github.json#L4-L4) [workflows/rest.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rest.json#L4-L4) | the postconditions hold | — |

## UC-NNX-04: Run the recurring 15-minute timer job

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-NNX-04-01 | every 15 minutes: main flow [workflows/rss.json:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/n8n/workflows/rss.json#L4-L4) | the postconditions hold | — |

