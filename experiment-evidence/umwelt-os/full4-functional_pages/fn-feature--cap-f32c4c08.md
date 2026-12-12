# System Health and Operations Monitoring

## What It Is For

A background timer collects health samples, and those samples are kept under a retention policy. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) Operators can review metrics, data quality, and queue summaries to spot problems early. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)

```mermaid
flowchart LR
  u1["GET /api/v1/system/graph/reconcile/ run…"]
  a1("User with workspace read access")
  u2["Check system readiness"]
  a2("External client")
  u3["Retrieve one system run"]
  a3("User with owner access")
  u4["Record system health checks"]
  a4("Timer")
  e1[("SystemHealthSample")]
  e2[("SystemHistorySettings")]
  u5["save history settings Health history re…"]
  a5("owner")
  u6["View / search System page"]
  u7["View / search Timeline page"]
  u8["View / search"]
  u9["View / search SystemHistorySettings"]
  u10["View / search"]
  u11["View / search"]
  u12["View / search"]
  a1 --> u1
  a2 --> u2
  a3 --> u3
  a4 --> u4
  u4 -->|"C/D"| e1
  u4 -.->|"R"| e2
  a5 --> u5
  u5 -->|"U"| e2
  a5 --> u6
  u6 -.->|"R"| e2
  a1 --> u7
  a3 --> u8
  a5 --> u9
  u9 -.->|"R"| e2
  a5 --> u10
  a5 --> u11
  a5 --> u12
```

[temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)

> 1 more use cases are listed in the table below.

## Who Uses It

- Timer
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-SYS-03 | GET /api/v1/system/graph/reconcile/{run_id} | The system checks that the request does not break this rule: Reconciliation run not found. | GET /api/v1/system/graph/reconcile/{run_id} | below [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) |
| UC-SYS-02 | Check system readiness | External client calls GET /api/v1/system/ready. | GET /api/v1/system/ready | below [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57) |
| UC-SYS-01 | Retrieve one system run | The system checks that the request does not break this rule: Run not found. | GET /api/v1/system/runs/{kind}/{run_id} | below [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) |
| UC-SYS-04 | Record system health checks | The system deletes System Health Check. | 60 | below [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532) |
| UC-SYS-05 | save history settings Health history retention settings | The system updates Health history retention settings. | owner submits History retention | below [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) |
| UC-SYS-06 | View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates. |  | owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on System page | below [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115) |
| UC-SYS-07 | Load more events |  | User with workspace read access chooses "Load more events" on Timeline page | below [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) |
| UC-SYS-09 | 70. SYSTEM HEALTH |  | User with owner access starts "70. SYSTEM HEALTH" on the screen | below [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110) |
| UC-SYS-10 | View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates. |  | owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on the screen | below [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119) |
| UC-SYS-11 | get metrics |  | owner starts "get metrics" on the screen | below [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) |
| UC-SYS-12 | get quality |  | owner starts "get quality" on the screen | below [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102) |
| UC-SYS-13 | get queue summary |  | owner starts "get queue summary" on the screen | below [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106) |
| UC-SYS-08 | Refresh |  | owner chooses "Refresh" on Operations page | below [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93) |

### UC-SYS-03: GET /api/v1/system/graph/reconcile/{run_id}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-03 | The system checks that the request does not break this rule: Reconciliation run not found. | User with workspace read access | GET /api/v1/system/graph/reconcile/{run_id} | inferred [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant s1 as System
  a1->>s1: GET /api/v1/system/graph/reconcile/ run…
  s1->>s1: validates the request
  s1->>s1: checks workspace id
  s1->>s1: checks workspace owner user id
  s1-->>a1: result
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: Instance operator identity is required
  end
  break rejected
  s1-->>a1: A valid workspace and positive revision…
  end
  Note over s1: 6 more exceptions: see table
```

[temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)

#### Preconditions

- Requires workspace read. [temporal/routes.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L95-L95)

#### Main Flow

1. User with workspace read access calls GET /api/v1/system/graph/reconcile/{run_id}. [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)
2. The system checks the structure of the incoming request. [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97) [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)
3. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
5. The system recalculates queued. [temporal/public.py:1101-1101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L1101-L1101)
6. The system checks that the request does not break this rule: Reconciliation run not found. [temporal/routes.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L102-L103)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E6 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E10 | Rejected with "Reconciliation run not found" when no reconciliation run is found for the requested run ID [temporal/routes.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L102-L103) | Reconciliation run not found |  | [BR-SYS-09](fn-rules--cap-f32c4c08) |


#### Business Rules

[BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4391](fn-rules--cap-gen), [BR-GEN-4394](fn-rules--cap-gen), [BR-GEN-4415](fn-rules--cap-gen), [BR-GEN-4422](fn-rules--cap-gen), [BR-SYS-09](fn-rules--cap-f32c4c08), [BR-SYS-15](fn-rules--cap-f32c4c08) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)



### UC-SYS-02: Check system readiness

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-02 | External client calls GET /api/v1/system/ready. | External client | GET /api/v1/system/ready | inferred [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57) |

#### Main Flow

1. External client calls GET /api/v1/system/ready. [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)


> Coverage: the analysed code path for this use case is incomplete.


### UC-SYS-01: Retrieve one system run

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-01 | The system checks that the request does not break this rule: Run not found. | User with owner access | GET /api/v1/system/runs/{kind}/{run_id} | inferred [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) |

```mermaid
sequenceDiagram
  participant a1 as User with owner access
  participant s1 as System
  a1->>s1: Retrieve one system run
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks
  s1-->>a1: result
  break rejected
  s1-->>a1: Run not found
  end
```

[observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)

#### Preconditions

- Requires owner. [observability/operations_routes.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L47-L47)

#### Main Flow

1. User with owner access calls GET /api/v1/system/runs/{kind}/{run_id}. [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
2. The run identifier must match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks the incoming request. [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
4. The system calculates the usage estimated cost for the run, which is not authoritative billing. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)
5. The system checks whether a run was found and rejects the request when no result is returned. [observability/operations_routes.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L51-L52)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Run not found" when no run is found for the requested kind and run ID [observability/operations_routes.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L51-L52) | Run not found |  | [BR-SYS-10](fn-rules--cap-f32c4c08) |


#### Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-SYS-03](fn-rules--cap-f32c4c08), [BR-SYS-04](fn-rules--cap-f32c4c08), [BR-SYS-10](fn-rules--cap-f32c4c08), [BR-SYS-16](fn-rules--cap-f32c4c08) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)



### UC-SYS-04: Record system health checks

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-04 | The system deletes System Health Check. | Timer | 60 | inferred [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532) |

```mermaid
sequenceDiagram
  participant a1 as Timer
  participant s1 as System
  participant d1 as Data SystemHistorySettings
  participant d2 as Data SystemHealthSample
  a1->>s1: Record system health checks
  s1->>d1: reads
  s1->>d2: deletes
  s1->>s1: checks
  s1->>d2: creates
  s1-->>a1: result
  break timeout error
  s1-->>a1: timeout error
  end
```

[worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)

#### Main Flow

1. The timer starts the system health check job every 60. [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
2. The system reads Health history retention settings. [observability/history.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L45-L45)
3. The job deletes System Health Check records that fall outside the retention settings. [observability/history.py:104-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L104-L106)
4. The system checks a condition that the request must meet. [system/health.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L41-L42)
5. The job calculates whether the queue is writable. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)
6. The job creates a new System Health Check record with the results. [observability/history.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L179-L187)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the PostgreSQL health state is not "healthy" [system/health.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L41-L42) | timeout error |  | [BR-SYS-08](fn-rules--cap-f32c4c08) |


#### Postconditions

- The job deletes System Health Check records that fall outside the retention settings. [observability/history.py:104-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L104-L106)
- The job creates a new System Health Check record with the results. [observability/history.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L179-L187)

#### Business Rules

[BR-SYS-08](fn-rules--cap-f32c4c08), [BR-SYS-14](fn-rules--cap-f32c4c08) [system/health.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L41-L42) [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)



### UC-SYS-05: save history settings Health history retention settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-05 | The system updates Health history retention settings. | owner | owner submits History retention | inferred [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) |

```mermaid
sequenceDiagram
  participant a1 as owner
  participant u1 as UI History retention
  participant s1 as System
  participant d1 as Data SystemHistorySettings
  a1->>u1: save history settings Health history re…
  u1->>s1: save history settings Health history re…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks retention days, sample interval…
  s1->>d1: updates
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: retention_days or sample_interval_minut…
  end
  break rejected
  s1-->>u1: History settings changed reload and ret…
  end
  break not allowed
  s1-->>u1: denied
  end
```

[observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Requires owner write. [observability/routes.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L84-L84)

#### Main Flow

1. owner submits History retention. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: retention_days or sample_interval_minutes is required. [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136)
5. The system checks the request and requires at least one of the retention days or the sample interval minutes to be given. [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129)
6. The system updates Health history retention settings. [observability/history.py:69-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L69-L80)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "retention_days or sample_interval_minutes is required" when retention_days is None and sample_interval_minutes is None [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136) | retention_days or sample_interval_minutes is required |  | [BR-SYS-12](fn-rules--cap-f32c4c08) |
| E3 | Rejected with "History settings changed; reload and retry" when the history settings row is missing [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83) | History settings changed; reload and retry |  | [BR-SYS-11](fn-rules--cap-f32c4c08) |
| E4 | If the user does not have the required role, the action is denied. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) | denied |  | — |


#### Postconditions

- The system updates Health history retention settings. [observability/history.py:69-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L69-L80)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SYS-01](fn-rules--cap-f32c4c08), [BR-SYS-02](fn-rules--cap-f32c4c08), [BR-SYS-05](fn-rules--cap-f32c4c08), [BR-SYS-06](fn-rules--cap-f32c4c08), [BR-SYS-11](fn-rules--cap-f32c4c08), [BR-SYS-12](fn-rules--cap-f32c4c08) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)



### UC-SYS-06: View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates.

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-06 | not stated | owner | owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on System page | inferred [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115) |

```mermaid
sequenceDiagram
  participant a1 as owner
  participant u1 as UI System page
  participant s1 as System
  a1->>u1: View/Search SystemHistorySettings
  u1->>s1: View/Search SystemHistorySettings
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break not allowed
  s1-->>u1: denied
  end
```

[observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)
- Requires owner. [observability/routes.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L64-L64) [observability/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L100-L100)

#### Main Flow

1. owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on System page. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system recalculates pg tps avg. [observability/history.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L237-L237)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the user does not have the required role, the action is denied. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115) | denied |  | — |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SYS-13](fn-rules--cap-f32c4c08) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)



### UC-SYS-07: Load more events

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-07 | not stated | User with workspace read access | User with workspace read access chooses "Load more events" on Timeline page | inferred [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Timeline page
  participant s1 as System
  a1->>u1: Load more events
  u1->>s1: Load more events
  s1->>s1: checks
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1-->>u1: result
  break rejected
  s1-->>u1: Browser download limit exceeded
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Status batch exceeds100 versions
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  Note over s1: 8 more exceptions: see table
```

[knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)

#### Preconditions

- Requires workspace read. [temporal/routes.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L46-L46)

#### Main Flow

1. User with workspace read access opens Timeline page and chooses "Load more events". [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
2. The system checks that the request does not break this rule: Browser download limit exceeded. [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system validates the request. [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97) [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "Browser download limit exceeded". [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E2 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E3 | If the condition is not met, the system shows "Status batch exceeds100 versions". [temporal/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L592-L593) | Status batch exceeds100 versions |  | [BR-GEN-2121](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2121](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4391](fn-rules--cap-gen), [BR-GEN-4394](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [temporal/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L592-L593) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)



### UC-SYS-09: 70. SYSTEM HEALTH

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-09 | not stated | User with owner access | User with owner access starts "70. SYSTEM HEALTH" on the screen | inferred [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110) |

```mermaid
sequenceDiagram
  participant a1 as User with owner access
  participant s1 as System
  a1->>s1: 70. SYSTEM HEALTH
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break timeout error
  s1-->>a1: timeout error
  end
```

[observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)

#### Preconditions

- Requires owner. [system/routes.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L25-L25)

#### Main Flow

1. User with owner access starts "70. SYSTEM HEALTH" on the screen. [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system recalculates queue writable. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the request is rejected (timeout error). [system/health.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L41-L42) | timeout error |  | [BR-SYS-08](fn-rules--cap-f32c4c08) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SYS-08](fn-rules--cap-f32c4c08), [BR-SYS-14](fn-rules--cap-f32c4c08) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)



### UC-SYS-10: View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates.

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-10 | not stated | owner | owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on the screen | inferred [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119) |

```mermaid
sequenceDiagram
  participant a1 as owner
  participant s1 as System
  a1->>s1: View/Search SystemHistorySettings
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break not allowed
  s1-->>a1: denied
  end
```

[observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)
- Requires owner. [observability/routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L74-L74)

#### Main Flow

1. owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on the screen. [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the user does not have the required role, the action is denied. [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119) | denied |  | — |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)



### UC-SYS-11: get metrics

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-11 | not stated | owner | owner starts "get metrics" on the screen | inferred [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) |

```mermaid
sequenceDiagram
  participant a1 as owner
  participant s1 as System
  a1->>s1: get metrics
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break not allowed
  s1-->>a1: denied
  end
```

[observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)
- Requires owner. [observability/routes.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L34-L34)

#### Main Flow

1. owner starts "get metrics" on the screen. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the user does not have the required role, the action is denied. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) | denied |  | — |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)



### UC-SYS-12: get quality

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-12 | not stated | owner | owner starts "get quality" on the screen | inferred [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102) |

```mermaid
sequenceDiagram
  participant a1 as owner
  participant s1 as System
  a1->>s1: get quality
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break not allowed
  s1-->>a1: denied
  end
```

[observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)
- Requires owner. [observability/operations_routes.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L27-L27)

#### Main Flow

1. owner starts "get quality" on the screen. [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the user does not have the required role, the action is denied. [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102) | denied |  | — |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)



### UC-SYS-13: get queue summary

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-13 | not stated | owner | owner starts "get queue summary" on the screen | inferred [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106) |

```mermaid
sequenceDiagram
  participant a1 as owner
  participant s1 as System
  a1->>s1: get queue summary
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break not allowed
  s1-->>a1: denied
  end
```

[observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)
- Requires owner. [observability/operations_routes.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L36-L36)

#### Main Flow

1. owner starts "get queue summary" on the screen. [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the user does not have the required role, the action is denied. [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106) | denied |  | — |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)



### UC-SYS-08: Refresh

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SYS-08 | not stated | owner | owner chooses "Refresh" on Operations page | inferred [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93) |

```mermaid
sequenceDiagram
  participant a1 as owner
  participant u1 as UI Operations page
  participant s1 as System
  a1->>u1: Refresh
  u1->>s1: Refresh
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break not allowed
  s1-->>u1: denied
  end
```

[observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Requires owner. [observability/routes.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L44-L44)

#### Main Flow

1. owner opens Operations page and chooses "Refresh". [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
6. The system recalculates usage estimated cost. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the user does not have the required role, the action is denied. [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93) | denied |  | — |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SYS-03](fn-rules--cap-f32c4c08), [BR-SYS-04](fn-rules--cap-f32c4c08), [BR-SYS-16](fn-rules--cap-f32c4c08) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)



## Screens

| Screen | Route |
|---|---|
| History retention [observability/history-retention.tsx:21-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/history-retention.tsx#L21-L34) | — |
| System page  | — |
| Timeline page [timeline/timeline-page.tsx:26-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/timeline/timeline-page.tsx#L26-L44) | — |
| Operations page [observability/operations-page.tsx:14-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/operations-page.tsx#L14-L59) | — |

### Timeline page

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Timeline page</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Timeline</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Source</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Entity</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Event type</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">From date</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">yyyy-mm-dd</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Until</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">yyyy-mm-dd</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Time precision</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Apply filters</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Clear search</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Clear filters</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more events</span></div></div></div>

[timeline/timeline-page.tsx:26-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/timeline/timeline-page.tsx#L26-L44) [timeline/timeline-page.tsx:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/timeline/timeline-page.tsx#L64-L65)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Source | select | — | — |
| Entity | select | — | — |
| Event type | text | — | — |
| From date | date | — | — |
| Until | date | — | — |
| Time precision | select | — | — |
| Apply filters | button | — | — |
| Clear search | button | — | — |
| Retry | button | — | — |
| Clear filters | button | — | — |
| Load more events | button | `timeline.isFetchingNextPage` | — |

### History retention

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>History retention</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Automatic collection</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">History retention</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div><div style="font-size:11px;opacity:.7">History retention must be between 1 and 90</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Automatic collection</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">save history settings Health history retention settings</span></div></div></div>

[observability/history-retention.tsx:21-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/history-retention.tsx#L21-L34) [observability/history-retention.tsx:46-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/history-retention.tsx#L46-L50)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| History retention | select | BR-SYS-05 | — |
| Automatic collection | select | — | — |
| save history settings Health history retention settings | button (primary) | — | UC-SYS-05 |

### Operations page

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Operations page</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Operations and data quality</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Run type</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Refresh</span></div></div></div>

[observability/operations-page.tsx:14-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/operations-page.tsx#L14-L59) [observability/operations-page.tsx:32-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/operations-page.tsx#L32-L34)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Run type | select | — | — |
| Refresh | button | — | — |

## Data

```mermaid
erDiagram
  e1["SystemHealthSample"] {
    int id
    datetime sampled_at
    str overall
    dictstr components
    int queue_backlog
    dictstr db_stats
  }
  e2["SystemHistorySettings"] {
    int id
    int retention_days
    int sample_interval_minutes
    int revision
    datetime updated_at
  }
```

[observability/models.py:32-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/models.py#L32-L47) [observability/models.py:50-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/models.py#L50-L69)

## Rules

The business rules of this feature are listed in [Business Rules: System Health and Operations Monitoring](fn-rules--cap-f32c4c08): 12 validation, 5 calculation, 3 integrity [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136).

## Traceability

| Use case | Code |
|---|---|
| UC-SYS-03 | `reconcile_run` [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) |
| UC-SYS-02 | `ready` [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57) |
| UC-SYS-01 | `read_run_detail` [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) |
| UC-SYS-04 | `sample_system_health` [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532) |
| UC-SYS-05 | `saveHistorySettings` [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) |
| UC-SYS-06 | — [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115) |
| UC-SYS-07 | — [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) |
| UC-SYS-09 | — [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110) |
| UC-SYS-10 | — [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119) |
| UC-SYS-11 | — [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) |
| UC-SYS-12 | — [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102) |
| UC-SYS-13 | — [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106) |
| UC-SYS-08 | — [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93) |
