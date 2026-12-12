# System Health and Operations Observability

## What It Is For

Health checks record only component statuses and response times, with no personal data. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) An external client can check whether the system is ready. [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57) Graph status views, metric summaries, quality indicators, and queue summaries help reveal backlogs and declining performance. [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) The feature also estimates usage cost for each run from input and output token counts and their per-thousand rates. [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) Cost rates cannot be negative. [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295) Health history is kept for a configurable period of 1 to 90 days. [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129) [sources/_purge_jobs.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_purge_jobs.py#L586-L586) Retention settings require either a retention period or a sampling interval. [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136) If the settings cannot be found or are in a changing state, the system rejects the change and asks the user to reload and retry. [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-SYS-03 | [GET /api/v1/system/graph/reconcile/{run_id}](fn-uc--UC-SYS-03) | command | External client [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) |
| UC-SYS-02 | Check system readiness | command | External client [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57) |
| UC-SYS-01 | Retrieve a system run record | command | External client [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) |
| UC-SYS-04 | 60 System Health Snapshot | command | Timer [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532) |
| UC-SYS-05 | [save history settings Health History Retention Settings](fn-uc--UC-SYS-05) | command | owner [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) |
| UC-SYS-06 | View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates. | query | owner [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115) |
| UC-SYS-08 | get graph statuses | query | Any authenticated user [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) |
| UC-SYS-09 | 70. SYSTEM HEALTH | query | Any authenticated user [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110) |
| UC-SYS-10 | View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates. | query | owner [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119) |
| UC-SYS-11 | get metrics | query | owner [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) |
| UC-SYS-12 | get quality | query | owner [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102) |
| UC-SYS-13 | get queue summary | query | owner [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106) |
| UC-SYS-07 | Refresh | query | owner [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93) |

### UC-SYS-02: Check system readiness

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-02 [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)
- Goal: External client calls GET /api/v1/system/ready. [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)
- Actors: External client [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)
- Trigger: GET /api/v1/system/ready [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)
- Confidence: inferred [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)

#### Main Flow

1. The external client sends a readiness check request to the system. [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)


> Coverage: the analysed code path for this use case is incomplete.


### UC-SYS-01: Retrieve a system run record

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-01 [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
- Goal: The system calculates usage estimated cost ((tokens_in * input_per_1k + tokens_out * output_per_1k) / 1000). [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
- Actors: External client [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
- Trigger: GET /api/v1/system/runs/{kind}/{run_id} [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
- Confidence: inferred [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)

#### Preconditions

- Requires owner. [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)

#### Main Flow

1. The external client requests a system run record by its kind and run identifier. [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
2. The system validates that the run identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the input rate per 1k is at least 0 and that the output rate per 1k is at least 0. [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
4. The system calculates the usage estimated cost as (tokens in × input rate per 1k + tokens out × output rate per 1k) / 1000. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-SYS-03: Input per 1 k must be at least 0 [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294)
- BR-SYS-04: Output per 1 k must be at least 0 [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
- BR-SYS-14: The condition of this rule could not be worded in business terms. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)



### UC-SYS-04: 60 System Health Snapshot

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-04 [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
- Goal: The system deletes System Health Snapshot. [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
- Actors: Timer [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
- Trigger: 60 [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
- Confidence: inferred [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)

#### Main Flow

1. The timer starts the system health job at the interval 60. [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
2. The system reads Health History Retention Settings. [observability/history.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L45-L45)
3. The system deletes System Health Snapshot. [observability/history.py:104-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L104-L106)
4. The job calculates whether the queue is writable by comparing its used capacity against its maximum capacity scaled by the queue-full ratio. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)
5. The system creates System Health Snapshot. [observability/history.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L179-L187)

#### Postconditions

- The system deletes System Health Snapshot. [observability/history.py:104-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L104-L106)
- The system creates System Health Snapshot. [observability/history.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L179-L187)

#### Business Rules

- BR-SYS-12: The condition of this rule could not be worded in business terms. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)



### UC-SYS-06: View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates.

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-06 [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)
- Goal: not stated [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)
- Actors: owner [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)
- Trigger: owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on System page [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)
- Confidence: inferred [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)
- Requires get auth redis, owner. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)

#### Main Flow

1. owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on System page. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system calculates pg tps avg (round(float(r.xact_last - r.xact_first) / float(r.xact_t_last - r.xact_t_first), 2)). [observability/history.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L237-L237)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-SYS-11: The condition of this rule could not be worded in business terms. [observability/history.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L237-L237)

#### Screens

- System page [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)



### UC-SYS-08: get graph statuses

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-08 [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
- Goal: not stated [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
- Actors: Any authenticated user [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
- Trigger: Any authenticated user starts "get graph statuses" on the screen [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
- Confidence: inferred [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)

> Note: +2 more in the rule catalogue [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)

#### Preconditions

- Requires workspace read. [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)

#### Main Flow

1. Any authenticated user starts "get graph statuses" on the screen. [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97) [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Status batch exceeds100 versions". [temporal/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L592-L593)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1834: Rejected with "Status batch exceeds100 versions" when more than 100 version identifiers are supplied for the status check [temporal/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L592-L593)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3667: Document version id source generation must be unique [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97)
- BR-GEN-3670: Episode id must be unique [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)

#### Open Questions

- +2 more in the rule catalogue [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)



### UC-SYS-09: 70. SYSTEM HEALTH

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-09 [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)
- Goal: not stated [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)
- Actors: Any authenticated user [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)
- Trigger: Any authenticated user starts "70. SYSTEM HEALTH" on the screen [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)
- Confidence: inferred [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)

#### Preconditions

- Requires get auth redis, owner. [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)

#### Main Flow

1. Any authenticated user starts "70. SYSTEM HEALTH" on the screen. [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system calculates queue writable (used_bytes &lt; max_bytes * QUEUE_FULL_RATIO). [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-SYS-12: The condition of this rule could not be worded in business terms. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)



### UC-SYS-10: View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates.

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-10 [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)
- Goal: not stated [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)
- Actors: owner [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)
- Trigger: owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on the screen [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)
- Confidence: inferred [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)
- Requires owner. [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)

#### Main Flow

1. owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on the screen. [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)



### UC-SYS-11: get metrics

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-11 [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)
- Goal: not stated [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)
- Actors: owner [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)
- Trigger: owner starts "get metrics" on the screen [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)
- Confidence: inferred [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)
- Requires get auth redis, owner. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)

#### Main Flow

1. owner starts "get metrics" on the screen. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)



### UC-SYS-12: get quality

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-12 [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)
- Goal: not stated [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)
- Actors: owner [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)
- Trigger: owner starts "get quality" on the screen [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)
- Confidence: inferred [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)
- Requires owner. [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)

#### Main Flow

1. owner starts "get quality" on the screen. [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)



### UC-SYS-13: get queue summary

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-13 [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)
- Goal: not stated [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)
- Actors: owner [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)
- Trigger: owner starts "get queue summary" on the screen [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)
- Confidence: inferred [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)
- Requires owner. [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)

#### Main Flow

1. owner starts "get queue summary" on the screen. [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)



### UC-SYS-07: Refresh

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-07 [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Goal: not stated [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Actors: owner [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Trigger: owner chooses "Refresh" on Operations page [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Confidence: inferred [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Requires owner. [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)

#### Main Flow

1. owner opens Operations page and chooses "Refresh". [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
6. The system calculates usage estimated cost ((tokens_in * input_per_1k + tokens_out * output_per_1k) / 1000). [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-SYS-03: Input per 1 k must be at least 0 [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294)
- BR-SYS-04: Output per 1 k must be at least 0 [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
- BR-SYS-14: The condition of this rule could not be worded in business terms. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)

#### Screens

- Operations page [observability/operations-page.tsx:14-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/operations-page.tsx#L14-L59)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Observability](fn-tests--cap-f32c4c08) [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)



## Screens

| Screen | Route |
|---|---|
| History retention [observability/history-retention.tsx:21-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/history-retention.tsx#L21-L34) | — |
| System page  | — |
| Operations page [observability/operations-page.tsx:14-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/operations-page.tsx#L14-L59) | — |

## Data

- System Health Snapshot [observability/models.py:32-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/models.py#L32-L47)
- Health History Retention Settings [observability/models.py:50-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/models.py#L50-L69)

## Rules

The business rules of this feature are listed in [Business Rules: System Health and Operations Observability](fn-rules--cap-f32c4c08) [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136).

## Traceability

| Use case | Code |
|---|---|
| UC-SYS-03 | `reconcile_run` [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) |
| UC-SYS-02 | `ready` [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57) |
| UC-SYS-01 | `read_run_detail` [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) |
| UC-SYS-04 | `sample_system_health` [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532) |
| UC-SYS-05 | `saveHistorySettings` [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) |
| UC-SYS-06 | — [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115) |
| UC-SYS-08 | — [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) |
| UC-SYS-09 | — [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110) |
| UC-SYS-10 | — [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119) |
| UC-SYS-11 | — [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) |
| UC-SYS-12 | — [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102) |
| UC-SYS-13 | — [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106) |
| UC-SYS-07 | — [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93) |
