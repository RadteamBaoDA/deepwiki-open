# System Health and Operations Monitoring

## What It Is For

System Health and Operations Monitoring lets owners see whether the Umwelt-OS platform and the services it depends on are working as expected. It reports the health and configuration status of backing services, and it includes a public readiness check that outside monitoring tools can use to confirm the system is ready. Owners get read-only views of collection runs, queue state, and database statistics, which helps them follow background work as it moves through the system. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) Owners can also look up the status of a specific run and see its estimated usage cost, which the system recalculates when the view is opened. [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) Owners can review metrics and quality measures for the platform, giving them a summary of how well it is performing. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102) Graph reconciliation runs can be checked as well, and the system recalculates their status while work remains queued. [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) A scheduled sampler records instance-wide health samples at regular intervals, building a history of platform performance over time. Health samples are kept under a single retention policy, and the system removes samples that fall outside the retention period. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) Owners set how long health history is kept, with the retention period required to be between 1 and 90 days. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129) Each save must include a revision number of at least 1, and a save is rejected if the settings have changed or are missing, so the owner is asked to reload and retry. [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83) Price rates used for cost estimates cannot be negative, which keeps the usage cost figures reliable for budgeting. [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) For business leaders, this feature helps keep the platform dependable, controls how much monitoring history is stored, and provides visibility into operating costs. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)

## Who Uses It

- owner_admin_viewer_role
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-SYS-03 | GET /api/v1/system/graph/reconcile/{run_id} | command | External client [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94) |
| UC-SYS-02 | Check system readiness | command | External client [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57) |
| UC-SYS-01 | GET /api/v1/system/runs/{kind}/{run_id} | command | External client [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43) |
| UC-SYS-04 | Record system health samples | command | Timer [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532) |
| UC-SYS-05 | save history settings Health history retention settings | command | owner [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124) |
| UC-SYS-06 | View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates. | query | owner [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115) |
| UC-SYS-07 | Load more events | query | Any authenticated user [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456) |
| UC-SYS-09 | 70. SYSTEM HEALTH | query | Any authenticated user [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110) |
| UC-SYS-10 | View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates. | query | owner [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119) |
| UC-SYS-11 | get metrics | query | owner [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98) |
| UC-SYS-12 | get quality | query | owner [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102) |
| UC-SYS-13 | get queue summary | query | owner [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106) |
| UC-SYS-08 | Refresh | query | owner [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93) |

### UC-SYS-03: GET /api/v1/system/graph/reconcile/{run_id}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-03 [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)
- Goal: The system recalculates queued. [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)
- Actors: External client [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)
- Trigger: GET /api/v1/system/graph/reconcile/{run_id} [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)
- Confidence: inferred [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)

#### Preconditions

- Requires workspace read. [temporal/routes.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L95-L95)

#### Main Flow

1. External client calls GET /api/v1/system/graph/reconcile/{run_id}. [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)
2. The system checks the structure of the incoming request. [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97) [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)
3. The system checks that a valid workspace identifier is supplied. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
5. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
6. The system recalculates queued. [temporal/public.py:1101-1101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L1101-L1101)

#### Alternative and Exception Flows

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
- If the condition is not met, the system shows "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3667: Document version id source generation must be unique [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97)
- BR-GEN-3670: Episode id must be unique [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)
- BR-GEN-3691: Reservations evidence reservations has a value limit [temporal/models.py:61-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L61-L64)
- BR-GEN-3698: Source id generation ordinal must be unique [temporal/models.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L60-L60)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-SYS-12: The condition of this rule could not be worded in business terms. [temporal/public.py:1101-1101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L1101-L1101)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [temporal/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L93-L94)



### UC-SYS-02: Check system readiness

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-02 [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)
- Goal: External client calls GET /api/v1/system/ready. [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)
- Actors: External client [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)
- Trigger: GET /api/v1/system/ready [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)
- Confidence: inferred [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)

#### Main Flow

1. External client calls GET /api/v1/system/ready. [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [system/routes.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L56-L57)


> Coverage: the analysed code path for this use case is incomplete.


### UC-SYS-01: GET /api/v1/system/runs/{kind}/{run_id}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-01 [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
- Goal: The system recalculates usage estimated cost. [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
- Actors: External client [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
- Trigger: GET /api/v1/system/runs/{kind}/{run_id} [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
- Confidence: inferred [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)

#### Preconditions

- Requires owner. [observability/operations_routes.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L47-L47)

#### Main Flow

1. External client calls GET /api/v1/system/runs/{kind}/{run_id}. [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)
2. The system checks that the run identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks the request. [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
4. The system calculates the estimated usage cost. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)

#### Business Rules

- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-SYS-03: Price rate input per 1 k must be at least 0 [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294)
- BR-SYS-04: Price rate output per 1 k must be at least 0 [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
- BR-SYS-13: The condition of this rule could not be worded in business terms. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/operations_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L42-L43)



### UC-SYS-04: Record system health samples

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-04 [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
- Goal: The system deletes System Health Sample. [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
- Actors: Timer [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
- Trigger: 60 [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
- Confidence: inferred [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)

#### Main Flow

1. The timer starts the system health sampling run on the 60 schedule. [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)
2. The system reads Health history retention settings. [observability/history.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L45-L45)
3. The system deletes System Health Sample records that are older than the retention period. [observability/history.py:104-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L104-L106)
4. The system checks that the queue is writable. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)
5. The system creates a new System Health Sample record. [observability/history.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L179-L187)

#### Postconditions

- The system deletes System Health Sample records that are older than the retention period. [observability/history.py:104-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L104-L106)
- The system creates a new System Health Sample record. [observability/history.py:179-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L179-L187)

#### Business Rules

- BR-SYS-11: The condition of this rule could not be worded in business terms. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [worker/main.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L532-L532)



### UC-SYS-05: save history settings Health history retention settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-05 [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Goal: The system updates Health history retention settings. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Actors: owner [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Trigger: owner submits History retention [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Confidence: inferred [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
- Requires owner write. [observability/routes.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L84-L84)

#### Main Flow

1. owner submits History retention. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: retention_days or sample_interval_minutes is required. [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136)
5. The system validates the request. [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129)
6. The system updates Health history retention settings. [observability/history.py:69-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L69-L80)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "retention_days or sample_interval_minutes is required". [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136)
- If the condition is not met, the system shows "History settings changed; reload and retry". [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83)
- If the user does not have the required role, the action is denied. [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)

#### Postconditions

- The system updates Health history retention settings. [observability/history.py:69-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L69-L80)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SYS-01: History settings expected revision must be at least 1 [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128)
- BR-SYS-02: Retention_days or sample_interval_minutes is required [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136)
- BR-SYS-05: History retention must be between 1 and 90 [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129)
- BR-SYS-06: History retention must be between 1 and 90 [observability/schemas.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L129-L129)
- BR-SYS-08: Rejected with "History settings changed; reload and retry" when the health history retention settings record is missing or its state is None or history [observability/history.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L82-L83)
- BR-SYS-09: Rejected with "retention_days or sample_interval_minutes is required" when both the retention days and the sample interval minutes are none [observability/schemas.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L135-L136)

#### Screens

- History retention [observability/history-retention.tsx:21-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/history-retention.tsx#L21-L34)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L123-L124)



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
- Requires owner. [observability/routes.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L64-L64) [observability/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L100-L100)

#### Main Flow

1. owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on System page. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system recalculates pg tps avg. [observability/history.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L237-L237)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SYS-10: The condition of this rule could not be worded in business terms. [observability/history.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/history.py#L237-L237)

#### Screens

- System page [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L185-L185) [observability/api.ts:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L115-L115)



### UC-SYS-07: Load more events

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-07 [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
- Goal: not stated [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
- Actors: Any authenticated user [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
- Trigger: Any authenticated user chooses "Load more events" on Timeline page [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
- Confidence: inferred [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)

> Note: +2 more in the rule catalogue [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)

#### Preconditions

- Requires workspace read. [temporal/routes.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L46-L46)

#### Main Flow

1. Any authenticated user opens Timeline page and chooses "Load more events". [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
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

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1845: Rejected with "Status batch exceeds100 versions" when the number of version IDs exceeds 100 in the status state [temporal/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L592-L593)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3667: Document version id source generation must be unique [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97)
- BR-GEN-3670: Episode id must be unique [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Timeline page [timeline/timeline-page.tsx:26-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/timeline/timeline-page.tsx#L26-L44)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [knowledge/api.ts:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L456-L456)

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

- Requires owner. [system/routes.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/routes.py#L25-L25)

#### Main Flow

1. Any authenticated user starts "70. SYSTEM HEALTH" on the screen. [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system recalculates queue writable. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SYS-11: The condition of this rule could not be worded in business terms. [system/health.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/system/health.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L110-L110)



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
- Requires owner. [observability/routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L74-L74)

#### Main Flow

1. owner starts "View/Search Singleton retention policy for health samples, revision-fenced for compare-and-set updates." on the screen. [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L119-L119)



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
- Requires owner. [observability/routes.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L34-L34)

#### Main Flow

1. owner starts "get metrics" on the screen. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L98-L98)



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
- Requires owner. [observability/operations_routes.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L27-L27)

#### Main Flow

1. owner starts "get quality" on the screen. [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L102-L102)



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
- Requires owner. [observability/operations_routes.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/operations_routes.py#L36-L36)

#### Main Flow

1. owner starts "get queue summary" on the screen. [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L106-L106)



### UC-SYS-08: Refresh

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-SYS-08 [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Goal: not stated [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Actors: owner [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Trigger: owner chooses "Refresh" on Operations page [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Confidence: inferred [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)

#### Preconditions

- Only owner can run this use case. [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
- Requires owner. [observability/routes.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/routes.py#L44-L44)

#### Main Flow

1. owner opens Operations page and chooses "Refresh". [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294) [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
6. The system recalculates usage estimated cost. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SYS-03: Price rate input per 1 k must be at least 0 [core/telemetry.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L294-L294)
- BR-SYS-04: Price rate output per 1 k must be at least 0 [core/telemetry.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L295-L295)
- BR-SYS-13: The condition of this rule could not be worded in business terms. [core/telemetry.py:343-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/telemetry.py#L343-L345)

#### Screens

- Operations page [observability/operations-page.tsx:14-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/operations-page.tsx#L14-L59)

#### Test Scenarios

- [Test Scenarios: System Health and Operations Monitoring](fn-tests--cap-f32c4c08) [observability/api.ts:93-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/api.ts#L93-L93)



## Screens

| Screen | Route |
|---|---|
| History retention [observability/history-retention.tsx:21-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/history-retention.tsx#L21-L34) | — |
| System page  | — |
| Timeline page [timeline/timeline-page.tsx:26-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/timeline/timeline-page.tsx#L26-L44) | — |
| Operations page [observability/operations-page.tsx:14-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observability/operations-page.tsx#L14-L59) | — |

## Data

- System Health Sample [observability/models.py:32-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/models.py#L32-L47)
- Health history retention settings [observability/models.py:50-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/models.py#L50-L69)

## Rules

The business rules of this feature are listed in [Business Rules: System Health and Operations Monitoring](fn-rules--cap-f32c4c08) [observability/schemas.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L128-L128) [observability/schemas.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/schemas.py#L136-L136).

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
