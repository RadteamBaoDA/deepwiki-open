# Personal data connectors and agent orchestration

## What It Is For

Owners can connect an API source from the source list so its data is collected into the workspace. Any signed-in user can also connect a data source and start its first collection run. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) Before relying on a connection, a user can save a connector configuration and verify that it can fetch data. Connectors can be saved and enabled directly from the editor footer. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) Setup checks the status of a Google connection and the provider's terms before the connection is used. [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060) [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064) Connection details can be viewed in a safe form that does not expose any access or refresh tokens. [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) An authenticated user can start an immediate collection run for a data source from the workspace settings screen and receives the outcome. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) A user can also start a collection run for a chosen connected source. [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972) An external client can ask the platform to crawl a registered connector source so that its documents are gathered into knowledge. [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568) Each collection run must also meet the conditions the system checks before it starts. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) A connector source is only available when the provider, workspace, and owner in the request match the source. [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709)

## Who Uses It

- browser.owner_principal
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-CON2-10 | Read an approval by identifier | command | External client [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) |
| UC-CON2-09 | GET /api/v1/connectors/{source_id}/oauth/google/status | command | External client [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) |
| UC-CON2-18 | Start a collection run for a connected data source | command | Any authenticated user [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972) |
| UC-CON2-13 | Request a crawl of a connector source | command | External client [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568) |
| UC-CON2-08 | decide approval | command | Any authenticated user [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) |
| UC-CON2-14 | Connect an API source | command | Any authenticated user [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-15 | Connect a source | command | Any authenticated user [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-16 | Trigger a collection run for a connector source | command | Any authenticated user [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-17 | Trigger on-demand collection for a data source | command | Any authenticated user [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-02 | Connect an API | command | Any authenticated user [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-03 | Save and enable a connector from the editor | command | Any authenticated user [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-04 | Save and test connector fetch | command | Any authenticated user [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-05 | Add Gmail source | command | Any authenticated user [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-06 | Deactivate a connector in workspace settings | command | Any authenticated user [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) |
| UC-CON2-07 | Save and test source fetch | command | Any authenticated user [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) |
| UC-CON2-19 | Validate draft connector | command | Any authenticated user [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632) |
| UC-CON2-01 | Acknowledge provider terms | command | Any authenticated user [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075) |
| UC-CON2-11 | Save connector configuration | command | Any authenticated user [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) |
| UC-CON2-12 | Save and test connector fetch configuration | command | Any authenticated user [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) |
| UC-CON2-21 | Acknowledge terms | query | Any authenticated user [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064) |
| UC-CON2-20 | Remove | query | Any authenticated user [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060) |
| UC-CON2-22 | Save configuration | query | Any authenticated user [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585) |

### UC-CON2-10: Read an approval by identifier

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-10 [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
- Goal: An external client retrieves a single approval record by its identifier, provided the identifier is valid and the system's multi-workspace flag is a proper boolean. [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
- Actors: External client [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
- Trigger: GET /api/v1/approvals/{approval_id} [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
- Confidence: inferred [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)

#### Preconditions

- Requires account, default workspace read. [agents/routes.py:297-297](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L297-L297) [agents/routes.py:298-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L298-L298)

#### Main Flow

1. The external client requests a specific approval by its identifier. [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
2. The system checks that the approval identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: invariant violated: unexpected type for flag. [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Business Rules

- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)



### UC-CON2-09: GET /api/v1/connectors/{source_id}/oauth/google/status

#### Summary

- Id: UC-CON2-09 [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)
- Goal: An external client retrieves safe Google connection metadata for a connector source in its workspace without receiving any access or refresh tokens. [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)
- Actors: External client [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)
- Trigger: GET /api/v1/connectors/{source_id}/oauth/google/status [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)
- Confidence: confirmed [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)

#### Preconditions

- Requires account, workspace read. [connectors/oauth_routes.py:683-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L683-L683) [connectors/oauth_routes.py:684-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L684-L684)

#### Main Flow

1. External client calls GET /api/v1/connectors/{source_id}/oauth/google/status. [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)
2. The system checks that the source identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Workspace owner required. [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688)
4. The system looks up the connector source and checks that it exists and belongs to a supported provider. [connectors/oauth_routes.py:699-700](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L699-L700)
5. The system checks that the request does not break this rule: Connector source not found. [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Workspace owner required". [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688)
- If the connector source does not exist or its provider is not supported, the request fails with "Source not found". [connectors/oauth_routes.py:699-700](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L699-L700)
- If the condition is not met, the system shows "Connector source not found". [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709)

#### Business Rules

- BR-CON2-01: Rejected with "Connector source not found" when the grant's provider differs from the source's provider, its workspace differs from the scope's workspace, or its owner differs from the scope's user [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709)
- BR-CON2-02: Rejected with "Workspace owner required" when multi-workspace mode is enabled and the scope role is anything other than owner (state owner; roles owner, scope role, workspace owner) [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688)
- BR-GEN-1018: Rejected with "Source not found" when the connector source cannot be found, in state None [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529)
- BR-GEN-1568: Rejected with "Workspace owner required" when the caller is a workspace scope whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2709: Rejected with "Source not found" [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529)
- BR-GEN-2967: Rejected with "Connector source not found" when the source is None or the source provider is not one of the supported providers [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)



### UC-CON2-18: Start a collection run for a connected data source

#### Summary

- Id: UC-CON2-18 [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972)
- Goal: An authenticated user starts a data collection run for a chosen connected source. [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972)
- Actors: Any authenticated user [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972)
- Trigger: POST /api/v1/connectors/sources/{source_id}/collect [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972)
- Confidence: confirmed [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972)

#### Main Flow

1. Any authenticated user requests a collection run for a chosen connected data source. [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972)


> Coverage: the analysed code path for this use case is incomplete.


### UC-CON2-13: Request a crawl of a connector source

#### Summary

- Id: UC-CON2-13 [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568)
- Goal: An external client asks the platform to start a crawl of a registered connector data source so its documents are collected into knowledge. [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568)
- Actors: External client [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568)
- Trigger: POST /api/v1/connectors/sources/{source_id}/crawl [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568)
- Confidence: confirmed [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568)

#### Main Flow

1. The external client sends a request to start a crawl for the given connector source. [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568)


> Coverage: the analysed code path for this use case is incomplete.


### UC-CON2-08: decide approval

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-08 [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
- Goal: The system checks a condition that the request must meet. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
- Actors: Any authenticated user [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
- Trigger: Any authenticated user starts "decide approval" on Conversation agent activity [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
- Confidence: inferred [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)

#### Main Flow

1. The authenticated user starts the decide approval action from the Conversation agent activity screen. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
2. The system submits the chosen decision for the approval to the server. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
3. The system checks whether the workspace context has changed since the request began. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. If the server response could not be read, the system checks again whether the workspace context has changed. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the server reported a failure for the response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system submits the chosen decision for the approval to the server. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Conversation agent activity [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)



### UC-CON2-14: Connect an API source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-14 [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Goal: An authenticated user connects an API source from the Source list so that its data can be collected into the workspace. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Actors: Any authenticated user [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Trigger: Any authenticated user chooses "Connect an API" on Source list [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Confidence: inferred [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Main Flow

1. The authenticated user chooses Connect an API from the Source list. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
2. The system sends a collection request for the selected source to the connector service. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a collection request for the selected source to the connector service. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Source list [sources/source-list.tsx:411-446](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-list.tsx#L411-L446)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)



### UC-CON2-15: Connect a source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-15 [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Goal: Any authenticated user connects a data source and starts its collection run. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Actors: Any authenticated user [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Trigger: Any authenticated user chooses "Connect a source" on Builtin pick step [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Confidence: inferred [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Main Flow

1. Any authenticated user chooses Connect a source on the built-in pick step. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
2. The system requests a collection run for the selected data source. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system requests a collection run for the selected data source. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Builtin pick step [sources/builtin-sources.tsx:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L370-L371)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)



### UC-CON2-16: Trigger a collection run for a connector source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-16 [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Goal: The system checks a condition that the request must meet. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Actors: Any authenticated user [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Trigger: Any authenticated user chooses "Collect now" on Run history [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Confidence: inferred [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Main Flow

1. Any authenticated user opens Run history and chooses "Collect now". [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
2. The system submits a collection request for the selected source to the connector service. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success before returning the result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system submits a collection request for the selected source to the connector service. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Run history [sources/source-entry.tsx:628-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-entry.tsx#L628-L643)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)



### UC-CON2-17: Trigger on-demand collection for a data source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-17 [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Goal: An authenticated user starts an immediate collection run for a data source from the workspace settings screen and receives the outcome. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Actors: Any authenticated user [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Trigger: Any authenticated user chooses "Collect now" on N 8 n settings workspace [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
- Confidence: inferred [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Main Flow

1. Any authenticated user chooses the Collect now action on the N 8 n settings workspace screen. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
2. The system sends a collection request for the selected data source to the connectors service. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response indicates success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a collection request for the selected data source to the connectors service. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- N 8 n settings workspace [settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)



### UC-CON2-02: Connect an API

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-02 [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Goal: The system checks a condition that the request must meet. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Actors: Any authenticated user [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Trigger: Any authenticated user chooses "Connect an API" on Source list [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Confidence: inferred [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Main Flow

1. The user chooses Connect an API from the source list. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
2. The system requests activation of the selected connector. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks the response returned from the activation request. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system requests activation of the selected connector. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Source list [sources/source-list.tsx:411-446](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-list.tsx#L411-L446)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)



### UC-CON2-03: Save and enable a connector from the editor

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-03 [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Goal: Let any authenticated user save and enable a connector from the editor footer actions. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Actors: Any authenticated user [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Trigger: Any authenticated user chooses "Save & enable" on Editor footer actions [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Confidence: inferred [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Main Flow

1. Any authenticated user chooses Save & enable in the editor footer actions. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
2. The system sends an activation request for the connector through the platform API. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks the response from the activation request. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends an activation request for the connector through the platform API. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Editor footer actions [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)



### UC-CON2-04: Save and test connector fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-04 [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Goal: Let a signed-in user save a connector configuration and verify that it can fetch data. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Actors: Any authenticated user [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Trigger: Any authenticated user chooses "Save and test fetch" on Configured editor [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Confidence: inferred [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Main Flow

1. The signed-in user chooses to save and test the fetch from the configured connector editor. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
2. The system sends the activation request for the connector to the external service. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success and, if it does not, returns the reported failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends the activation request for the connector to the external service. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Configured editor [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)



### UC-CON2-05: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-05 [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Goal: Let an authenticated user connect a Gmail source from the Starter pack wizard. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Actors: Any authenticated user [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Trigger: Any authenticated user chooses "Add Gmail source" on Starter pack wizard [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
- Confidence: inferred [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Main Flow

1. Any authenticated user chooses Add Gmail source on the Starter pack wizard screen. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
2. The system sends an activation request to connect the selected connector. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends an activation request to connect the selected connector. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)



### UC-CON2-06: Deactivate a connector in workspace settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-06 [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
- Goal: Let an authenticated user turn off a connector from workspace settings and confirm that the change is applied to the current workspace. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
- Actors: Any authenticated user [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
- Trigger: Any authenticated user chooses "Deactivate" on N 8 n settings workspace [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
- Confidence: inferred [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)

#### Main Flow

1. An authenticated user chooses Deactivate in the workspace settings screen. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
2. The system sends a request to deactivate the selected connector. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success or failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a request to deactivate the selected connector. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- N 8 n settings workspace [settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)



### UC-CON2-07: Save and test source fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-07 [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
- Goal: An authenticated user saves a source configuration and tests whether it can fetch data. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
- Actors: Any authenticated user [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
- Trigger: Any authenticated user chooses "Save and test fetch" on Source editor body [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
- Confidence: inferred [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)

#### Main Flow

1. An authenticated user chooses Save and test fetch in the source editor body. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
2. The system sends a deactivation request for the connector to the external service. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success before returning its content. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a deactivation request for the connector to the external service. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Source editor body [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)



### UC-CON2-19: Validate draft connector

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-19 [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)
- Goal: Let a signed-in user check a draft connector before it is used. [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)
- Actors: Any authenticated user [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)
- Trigger: Any authenticated user chooses "Validate draft" on Validate row [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)
- Confidence: inferred [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)

#### Main Flow

1. The signed-in user chooses Validate draft on the Validate row to start checking a draft connector. [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)
2. The system sends the draft connector to the server for validation. [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success and, if it does not, reports the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends the draft connector to the server for validation. [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Validate row [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)



### UC-CON2-01: Acknowledge provider terms

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-01 [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)
- Goal: An authenticated user records acceptance of a data source's provider terms so the source can be used. [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)
- Actors: Any authenticated user [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)
- Trigger: Any authenticated user chooses "Acknowledge terms" on Provider terms [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)
- Confidence: inferred [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)

#### Main Flow

1. Any authenticated user opens the Provider terms screen and chooses Acknowledge terms. [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)
2. The system records the user's acknowledgement of the source's provider terms. [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system records the user's acknowledgement of the source's provider terms. [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Provider terms [sources/provider-guide.tsx:268-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-guide.tsx#L268-L338)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)



### UC-CON2-11: Save connector configuration

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-11 [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
- Goal: An authenticated user saves a connector's configuration from the editor footer and gets a result or an error back. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
- Actors: Any authenticated user [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
- Trigger: Any authenticated user chooses "Save configuration" on Editor footer actions [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
- Confidence: inferred [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Main Flow

1. The authenticated user chooses Save configuration in the editor footer actions. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
2. The system sends the updated configuration to the connector's configuration endpoint. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response indicates success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends the updated configuration to the connector's configuration endpoint. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Editor footer actions [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)



### UC-CON2-12: Save and test connector fetch configuration

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-12 [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
- Goal: An authenticated user saves a connector's configuration and tests its fetch from the source editor. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
- Actors: Any authenticated user [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
- Trigger: Any authenticated user chooses "Save and test fetch" on Source editor body [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
- Confidence: inferred [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Main Flow

1. An authenticated user chooses Save and test fetch in the source editor body. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
2. The system saves the updated connector configuration for the selected connector. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports a failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system saves the updated connector configuration for the selected connector. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Source editor body [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)



### UC-CON2-21: Acknowledge terms

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-21 [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)
- Goal: not stated [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)
- Actors: Any authenticated user [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)
- Trigger: Any authenticated user chooses "Acknowledge terms" on Provider terms [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)
- Confidence: inferred [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)

#### Main Flow

1. Any authenticated user opens Provider terms and chooses "Acknowledge terms". [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)
2. The system calls GET /api/v1/connectors/sources/${id}/terms. [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Provider terms [sources/provider-guide.tsx:268-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-guide.tsx#L268-L338)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)



### UC-CON2-20: Remove

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-20 [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)
- Goal: not stated [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)
- Actors: Any authenticated user [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)
- Trigger: Any authenticated user chooses "Remove" on Coin gecko scope [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)
- Confidence: inferred [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)

#### Main Flow

1. Any authenticated user opens Coin gecko scope and chooses "Remove". [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)
2. The system calls GET /api/v1/connectors/${id}/coingecko/coins?q=${encodeURIComponent(query)}. [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Coin gecko scope [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)



### UC-CON2-22: Save configuration

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON2-22 [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)
- Goal: not stated [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)
- Actors: Any authenticated user [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)
- Trigger: Any authenticated user chooses "Save configuration" on Starter pack wizard [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)
- Confidence: inferred [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)

#### Main Flow

1. Any authenticated user opens Starter pack wizard and chooses "Save configuration". [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)
2. The system calls GET /api/v1/connectors/{id}/configuration. [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942)

#### Test Scenarios

- [Test Scenarios: Personal data connectors and agent orchestration](fn-tests--cap-1867d346) [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)



## Screens

| Screen | Route |
|---|---|
| Coin gecko scope  | — |
| Conversation agent activity  | — |
| N 8 n settings workspace [settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555) | — |
| Provider terms [sources/provider-guide.tsx:268-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-guide.tsx#L268-L338) | — |
| Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942) | — |
| Validate row  | — |

## Rules

The business rules of this feature are listed in [Business Rules: Personal data connectors and agent orchestration](fn-rules--cap-1867d346) [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-10 | Which business capability do the labels of cap-1867d346 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-CON2-10 | `read_approval` [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) |
| UC-CON2-09 | `google_connection_status` [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) |
| UC-CON2-18 | `trigger_collection` [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972) |
| UC-CON2-13 | `submit_crawl` [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568) |
| UC-CON2-08 | `decideApproval` [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) |
| UC-CON2-14 | `triggerCollection` [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-15 | `triggerCollection` [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-16 | `triggerCollection` [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-17 | `triggerCollection` [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-02 | `activateConnector` [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-03 | `activateConnector` [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-04 | `activateConnector` [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-05 | `activateConnector` [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-06 | `deactivateConnector` [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) |
| UC-CON2-07 | `deactivateConnector` [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) |
| UC-CON2-19 | `validateDraftConnector` [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632) |
| UC-CON2-01 | `acknowledgeProviderTerms` [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075) |
| UC-CON2-11 | `saveConnectorConfiguration` [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) |
| UC-CON2-12 | `saveConnectorConfiguration` [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) |
| UC-CON2-21 | — [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064) |
| UC-CON2-20 | — [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060) |
| UC-CON2-22 | — [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585) |
