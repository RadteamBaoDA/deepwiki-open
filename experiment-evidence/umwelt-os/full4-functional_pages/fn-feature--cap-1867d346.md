# External data source collection and connectors

## What It Is For

The external data source collection and connectors feature lets people bring information from outside services into their Umwelt-OS workspace so it can be used alongside their own material. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) Before a provider connection is used, the provider's terms are displayed and must be acknowledged. [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060) [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)

```mermaid
flowchart LR
  u1["Retrieve an approval by identifier"]
  a1("User with default workspace read access")
  u2["GET /api/v1/connectors/ source_id /oaut…"]
  a2("User with workspace read access")
  u3["Request collection for a connected data…"]
  a3("User not determined")
  u4["Request a crawl of a connector source"]
  a4("External client")
  u5["Decide an approval request"]
  u6["Connect an API"]
  u7["Connect a source"]
  u8["Trigger an immediate collection for a d…"]
  u9["Trigger collection for a connector sour…"]
  u10["Connect an API"]
  u11["Save and enable a connector"]
  u12["Save and test connector fetch"]
  a1 --> u1
  a2 --> u2
  a3 --> u3
  a4 --> u4
  a3 --> u5
  a3 --> u6
  a3 --> u7
  a3 --> u8
  a3 --> u9
  a3 --> u10
  a3 --> u11
  a3 --> u12
```

[agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)

> 10 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- Timer

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-CON2-10 | Retrieve an approval by identifier |  | GET /api/v1/approvals/{approval_id} | below [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) |
| UC-CON2-09 | GET /api/v1/connectors/{source_id}/oauth/google/status | The system checks that the request does not break this rule: Connector source not found. | GET /api/v1/connectors/{source_id}/oauth/google/status | below [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) |
| UC-CON2-18 | Request collection for a connected data source | Let a user ask Umwelt-OS to collect fresh data from one of their connected data sources. | POST /api/v1/connectors/sources/{source_id}/collect | below [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972) |
| UC-CON2-13 | Request a crawl of a connector source | External client calls POST /api/v1/connectors/sources/{source_id}/crawl. | POST /api/v1/connectors/sources/{source_id}/crawl | below [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568) |
| UC-CON2-08 | Decide an approval request | The system verifies response. | User (not determined) starts "Decide an approval request" on Conversation agent activity | below [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) |
| UC-CON2-14 | Connect an API | The system verifies response. | User (not determined) chooses "Connect an API" on Source list | below [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-15 | Connect a source | The system verifies response. | User (not determined) chooses "Connect a source" on Builtin pick step | below [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-16 | Trigger an immediate collection for a data source | The system verifies response. | User (not determined) chooses "Collect now" on Run history | below [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-17 | Trigger collection for a connector source |  | User (not determined) chooses "Collect now" on N 8 n settings workspace | below [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |
| UC-CON2-02 | Connect an API | Let a user connect an external API source to the workspace so its data can be collected. | User (not determined) chooses "Connect an API" on Source list | below [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-03 | Save and enable a connector | The system verifies response. | User (not determined) chooses "Save & enable" on Editor footer actions | below [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-04 | Save and test connector fetch | The system verifies response. | User (not determined) chooses "Save and test fetch" on Configured editor | below [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-05 | Add Gmail source |  | User (not determined) chooses "Add Gmail source" on Starter pack wizard | below [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |
| UC-CON2-06 | Deactivate connector | Turn off a connector from the workspace settings so it is deactivated. | User (not determined) chooses "Deactivate" on N 8 n settings workspace | below [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) |
| UC-CON2-07 | Save and test source fetch |  | User (not determined) chooses "Save and test fetch" on Source editor body | below [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) |
| UC-CON2-19 | Validate draft connector | The system verifies response. | User (not determined) chooses "Validate draft" on Validate row | below [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632) |
| UC-CON2-01 | Acknowledge provider terms | Record the user's acknowledgement of a connector source's provider terms. | User (not determined) chooses "Acknowledge terms" on Provider terms | below [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075) |
| UC-CON2-11 | Save connector configuration | The system verifies response. | User (not determined) chooses "Save configuration" on Editor footer actions | below [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) |
| UC-CON2-12 | Save and test connector fetch settings |  | User (not determined) chooses "Save and test fetch" on Source editor body | below [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) |
| UC-CON2-21 | Acknowledge terms |  | User (not determined) chooses "Acknowledge terms" on Provider terms | below [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064) |
| UC-CON2-20 | Remove |  | User (not determined) chooses "Remove" on Coin gecko scope | below [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060) |
| UC-CON2-22 | Save configuration |  | User (not determined) chooses "Save configuration" on Starter pack wizard | below [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585) |

### UC-CON2-10: Retrieve an approval by identifier

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-10 | The system checks that the request does not break this rule: invariant violated: unexpected type for flag. | User with default workspace read access | GET /api/v1/approvals/{approval_id} | inferred [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) |

```mermaid
sequenceDiagram
  participant a1 as User with default workspace read access
  participant s1 as System
  a1->>s1: Retrieve an approval by identifier
  s1->>s1: validates the request
  s1->>s1: checks flag
  s1-->>a1: result
  break rejected
  s1-->>a1: invariant violated unexpected type for…
  end
```

[agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)

#### Preconditions

- Requires account, default workspace read. [agents/routes.py:297-297](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L297-L297) [agents/routes.py:298-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L298-L298)

#### Main Flow

1. A user with default workspace read access requests one approval by its identifier. [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
2. The system checks that the approval identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: invariant violated: unexpected type for flag. [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "invariant violated: unexpected type for flag" when the multi-workspace flag is not of type bool [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) | invariant violated: unexpected type for flag |  | [BR-GEN-2521](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)



### UC-CON2-09: GET /api/v1/connectors/{source_id}/oauth/google/status

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-09 | The system checks that the request does not break this rule: Connector source not found. | User with workspace read access | GET /api/v1/connectors/{source_id}/oauth/google/status | confirmed [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant s1 as System
  a1->>s1: GET /api/v1/connectors/ source_id /oaut…
  s1->>s1: validates the request
  s1->>s1: checks scope role
  s1->>s1: checks source, source provider
  s1-->>a1: result
  break rejected
  s1-->>a1: Workspace owner required
  end
  break rejected
  s1-->>a1: Source not found
  end
  break rejected
  s1-->>a1: Connector source not found
  end
```

[connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)

#### Preconditions

- Requires account, workspace read. [connectors/oauth_routes.py:683-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L683-L683) [connectors/oauth_routes.py:684-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L684-L684)

#### Main Flow

1. User with workspace read access calls GET /api/v1/connectors/{source_id}/oauth/google/status. [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)
2. The system checks that the source identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Workspace owner required. [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688)
4. The system checks that the request does not break this rule: Source not found. [connectors/oauth_routes.py:699-700](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L699-L700)
5. The system checks that the request does not break this rule: Connector source not found. [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E2 | Rejected with "Source not found" when the connector source cannot be found [connectors/oauth_routes.py:699-700](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L699-L700) | Source not found |  | [BR-GEN-1096](fn-rules--cap-gen) |
| E3 | Rejected with "Connector source not found" when an existing connector grant belongs to a different provider, workspace, or user than the source or the requester [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) | Connector source not found |  | [BR-CON2-01](fn-rules--cap-1867d346) |


#### Business Rules

[BR-CON2-01](fn-rules--cap-1867d346), [BR-CON2-02](fn-rules--cap-1867d346), [BR-GEN-1096](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-3305](fn-rules--cap-gen), [BR-GEN-3622](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679)



### UC-CON2-18: Request collection for a connected data source

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-18 | Let a user ask Umwelt-OS to collect fresh data from one of their connected data sources. | User (not determined) | POST /api/v1/connectors/sources/{source_id}/collect | confirmed [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972) |

#### Main Flow

1. A user requests a collection run for a selected data source. [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972)


> Coverage: the analysed code path for this use case is incomplete.


### UC-CON2-13: Request a crawl of a connector source

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-13 | External client calls POST /api/v1/connectors/sources/{source_id}/crawl. | External client | POST /api/v1/connectors/sources/{source_id}/crawl | confirmed [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568) |

#### Main Flow

1. An external client sends a request to start a crawl of the selected connector source. [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568)


> Coverage: the analysed code path for this use case is incomplete.


### UC-CON2-08: Decide an approval request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-08 | The system verifies response. | User (not determined) | User (not determined) starts "Decide an approval request" on Conversation agent activity | inferred [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Conversation agent activity
  participant s1 as System
  participant x1 as POST /api/v1/approvals/ approval_id / d…
  a1->>u1: Decide an approval request
  u1->>s1: Decide an approval request
  s1->>x1: POST /api/v1/approvals/ approval_id / d…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)

#### Main Flow

1. User (not determined) starts "decide approval" on Conversation agent activity. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
2. The app sends the user's approve or reject decision for that approval to the server. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
3. If the server's reply cannot be read, the app checks whether the workspace has changed since the request started. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The app sends the user's approve or reject decision for that approval to the server. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)



### UC-CON2-14: Connect an API

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-14 | The system verifies response. | User (not determined) | User (not determined) chooses "Connect an API" on Source list | inferred [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Source list
  participant s1 as System
  participant x1 as POST /api/v1/connectors/sources/$ id /c…
  a1->>u1: Connect an API
  u1->>s1: Connect an API
  s1->>x1: POST /api/v1/connectors/sources/$ id /c…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Main Flow

1. The user chooses Connect an API from the Source list. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
2. The system sends a collection request for the selected source. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success and treats any unsuccessful response as a failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a collection request for the selected source. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)



### UC-CON2-15: Connect a source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-15 | The system verifies response. | User (not determined) | User (not determined) chooses "Connect a source" on Builtin pick step | inferred [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Builtin pick step
  participant s1 as System
  participant x1 as POST /api/v1/connectors/sources/$ id /c…
  a1->>u1: Connect a source
  u1->>s1: Connect a source
  s1->>x1: POST /api/v1/connectors/sources/$ id /c…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Main Flow

1. The user chooses Connect a source on the built-in pick step. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
2. The system sends a request to start collection for the selected source. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the reply reports a failure and rejects it if so. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a request to start collection for the selected source. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)



### UC-CON2-16: Trigger an immediate collection for a data source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-16 | The system verifies response. | User (not determined) | User (not determined) chooses "Collect now" on Run history | inferred [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Run history
  participant s1 as System
  participant x1 as POST /api/v1/connectors/sources/$ id /c…
  a1->>u1: Collect now
  u1->>s1: Trigger an immediate collection for a d…
  s1->>x1: POST /api/v1/connectors/sources/$ id /c…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Main Flow

1. User (not determined) opens Run history and chooses "Collect now". [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
2. The system submits a collection request for the selected data source. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system rejects the response if the collection request was not successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system submits a collection request for the selected data source. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)



### UC-CON2-17: Trigger collection for a connector source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-17 | Let a user request an immediate data collection for a connector source from the workspace settings screen. | User (not determined) | User (not determined) chooses "Collect now" on N 8 n settings workspace | inferred [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI N 8 n settings workspace
  participant s1 as System
  participant x1 as POST /api/v1/connectors/sources/$ id /c…
  a1->>u1: Collect now
  u1->>s1: Trigger collection for a connector sour…
  s1->>x1: POST /api/v1/connectors/sources/$ id /c…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Main Flow

1. A user (not determined) chooses Collect now on the N 8 n settings workspace screen. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
2. The app sends a collect request for the connector source to the server. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The app rejects the result when the server response is not successful and reports the failure from the response body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The app sends a collect request for the connector source to the server. [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007)



### UC-CON2-02: Connect an API

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-02 | Let a user connect an external API source to the workspace so its data can be collected. | User (not determined) | User (not determined) chooses "Connect an API" on Source list | inferred [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Source list
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /activate
  a1->>u1: Connect an API
  u1->>s1: Connect an API
  s1->>x1: POST /api/v1/connectors/$ id /activate
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Main Flow

1. The user chooses Connect an API from the Source list. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
2. The system activates the connector for the selected API source. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response was successful and reports a failure if it was not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system activates the connector for the selected API source. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)



### UC-CON2-03: Save and enable a connector

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-03 | The system verifies response. | User (not determined) | User (not determined) chooses "Save & enable" on Editor footer actions | inferred [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Editor footer actions
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /activate
  a1->>u1: Save enable
  u1->>s1: Save and enable a connector
  s1->>x1: POST /api/v1/connectors/$ id /activate
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Main Flow

1. A user chooses Save & enable in the editor footer actions. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
2. The system sends an activation request for the connector to the backend. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends an activation request for the connector to the backend. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)



### UC-CON2-04: Save and test connector fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-04 | The system verifies response. | User (not determined) | User (not determined) chooses "Save and test fetch" on Configured editor | inferred [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Configured editor
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /activate
  a1->>u1: Save and test fetch
  u1->>s1: Save and test connector fetch
  s1->>x1: POST /api/v1/connectors/$ id /activate
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Main Flow

1. The User (not determined) chooses Save and test fetch in the Configured editor. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
2. The system calls POST /api/v1/connectors/${id}/activate. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system calls POST /api/v1/connectors/${id}/activate. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)



### UC-CON2-05: Add Gmail source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-05 | A user adds a Gmail source from the starter pack wizard and the app activates it only while the workspace is still current. | User (not determined) | User (not determined) chooses "Add Gmail source" on Starter pack wizard | inferred [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Starter pack wizard
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /activate
  a1->>u1: Add Gmail source
  u1->>s1: Add Gmail source
  s1->>x1: POST /api/v1/connectors/$ id /activate
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Main Flow

1. The user chooses Add Gmail source in the starter pack wizard. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
2. The app sends a request to activate the Gmail connector. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The app checks whether the response reports failure and rejects the request if it does. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The app sends a request to activate the Gmail connector. [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934)



### UC-CON2-06: Deactivate connector

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-06 | Turn off a connector from the workspace settings so it is deactivated. | User (not determined) | User (not determined) chooses "Deactivate" on N 8 n settings workspace | inferred [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI N 8 n settings workspace
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /deactivate
  a1->>u1: Deactivate
  u1->>s1: Deactivate connector
  s1->>x1: POST /api/v1/connectors/$ id /deactivate
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)

#### Main Flow

1. The user chooses Deactivate for the connector in the workspace settings. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
2. The app sends a request to the server to deactivate the connector. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The app checks whether the response was unsuccessful and rejects it if so. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The app sends a request to the server to deactivate the connector. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)



### UC-CON2-07: Save and test source fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-07 | Allow a user to save a connector's source settings and test its fetch from the source editor while the request is still valid for the current workspace. | User (not determined) | User (not determined) chooses "Save and test fetch" on Source editor body | inferred [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Source editor body
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /deactivate
  a1->>u1: Save and test fetch
  u1->>s1: Save and test source fetch
  s1->>x1: POST /api/v1/connectors/$ id /deactivate
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)

#### Main Flow

1. A user chooses the Save and test fetch action in the source editor. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
2. The system sends a request to deactivate the selected connector. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a request to deactivate the selected connector. [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949)



### UC-CON2-19: Validate draft connector

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-19 | The system verifies response. | User (not determined) | User (not determined) chooses "Validate draft" on Validate row | inferred [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Validate row
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /validate-…
  a1->>u1: Validate draft
  u1->>s1: Validate draft connector
  s1->>x1: POST /api/v1/connectors/$ id /validate-…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)

#### Main Flow

1. The User (not determined) chooses the Validate draft action on the Validate row to start validating a draft connector. [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)
2. The system sends a validation request for the selected connector to the server. [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system rejects the reply when the server reports it was not successful and shows the failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a validation request for the selected connector to the server. [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632)



### UC-CON2-01: Acknowledge provider terms

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-01 | Record the user's acknowledgement of a connector source's provider terms. | User (not determined) | User (not determined) chooses "Acknowledge terms" on Provider terms | inferred [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Provider terms
  participant s1 as System
  participant x1 as PUT /api/v1/connectors/sources/$ id /te…
  a1->>u1: Acknowledge terms
  u1->>s1: Acknowledge provider terms
  s1->>x1: PUT /api/v1/connectors/sources/$ id /te…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)

#### Main Flow

1. The user acknowledges the provider terms on the Provider terms screen. [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)
2. The system submits the terms acknowledgement for the connector source. [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response is unsuccessful, and if it is, reports the failure and rejects the request. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system submits the terms acknowledgement for the connector source. [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075)



### UC-CON2-11: Save connector configuration

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-11 | The system verifies response. | User (not determined) | User (not determined) chooses "Save configuration" on Editor footer actions | inferred [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Editor footer actions
  participant s1 as System
  participant x1 as PUT /api/v1/connectors/$ id /configurat…
  a1->>u1: Save configuration
  u1->>s1: Save connector configuration
  s1->>x1: PUT /api/v1/connectors/$ id /configurat…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Main Flow

1. The user chooses Save configuration in the editor footer actions. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
2. The system sends the updated connector configuration to the server. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system rejects the save when the server response is not successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends the updated connector configuration to the server. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)



### UC-CON2-12: Save and test connector fetch settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-12 | Save a connector's configuration and immediately test its fetch so the user learns whether the new settings work. | User (not determined) | User (not determined) chooses "Save and test fetch" on Source editor body | inferred [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Source editor body
  participant s1 as System
  participant x1 as PUT /api/v1/connectors/$ id /configurat…
  a1->>u1: Save and test fetch
  u1->>s1: Save and test connector fetch settings
  s1->>x1: PUT /api/v1/connectors/$ id /configurat…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Main Flow

1. The user chooses Save and test fetch in the source editor body. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
2. The system submits the connector's updated configuration to the server. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)
3. If the response body cannot be read, the system checks whether the workspace has changed since the request began and rejects the result if it has. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. After reading the response body, the system checks again whether the workspace has changed and rejects the result if it has. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the server reported success and rejects the result if it did not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system submits the connector's updated configuration to the server. [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642)



### UC-CON2-21: Acknowledge terms

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-21 | not stated | User (not determined) | User (not determined) chooses "Acknowledge terms" on Provider terms | inferred [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Provider terms
  participant s1 as System
  participant x1 as GET /api/v1/connectors/sources/$ id /te…
  a1->>u1: Acknowledge terms
  u1->>s1: Acknowledge terms
  s1->>x1: GET /api/v1/connectors/sources/$ id /te…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)

#### Main Flow

1. User (not determined) opens Provider terms and chooses "Acknowledge terms". [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)
2. The system calls GET /api/v1/connectors/sources/${id}/terms. [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064)



### UC-CON2-20: Remove

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-20 | not stated | User (not determined) | User (not determined) chooses "Remove" on Coin gecko scope | inferred [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Coin gecko scope
  participant s1 as System
  participant x1 as GET /api/v1/connectors/$ id /coingecko/…
  a1->>u1: Remove
  u1->>s1: Remove
  s1->>x1: GET /api/v1/connectors/$ id /coingecko/…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)

#### Main Flow

1. User (not determined) opens Coin gecko scope and chooses "Remove". [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)
2. The system calls GET /api/v1/connectors/${id}/coingecko/coins?q=${encodeURIComponent(query)}. [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060)



### UC-CON2-22: Save configuration

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON2-22 | not stated | User (not determined) | User (not determined) chooses "Save configuration" on Starter pack wizard | inferred [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Starter pack wizard
  participant s1 as System
  participant x1 as GET /api/v1/connectors/ id /configurati…
  a1->>u1: Save configuration
  u1->>s1: Save configuration
  s1->>x1: GET /api/v1/connectors/ id /configurati…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)

#### Main Flow

1. User (not determined) opens Starter pack wizard and chooses "Save configuration". [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)
2. The system calls GET /api/v1/connectors/{id}/configuration. [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: External data source collection and connectors](fn-tests--cap-1867d346) [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585)



## Screens

| Screen | Route |
|---|---|
| Coin gecko scope  | — |
| Conversation agent activity  | — |
| N 8 n settings workspace [settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555) | — |
| Provider terms [sources/provider-guide.tsx:268-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-guide.tsx#L268-L338) | — |
| Starter pack wizard [sources/starter-pack-wizard.tsx:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.tsx#L942-L942) | — |
| Validate row  | — |

### Coin gecko scope

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Coin gecko scope</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">SEC EDGAR requires a declared contact. The email is sent only as the request User-Agent; recent filings for this company are collected.</div><div style="font-size:12px;opacity:.7">Unofficial Google News RSS search feed with no official API contract. The feed URL is built for you; you cannot enter one. Each item shows its publisher and links to the original article.</div><div style="font-size:12px;opacity:.7">Reads public posts only. No votes, comments, or private communities are collected.</div><div style="font-size:12px;opacity:.7">Choose exactly one of an account or a hashtag. Only public posts are read.</div><div style="font-size:12px;opacity:.7">Choose exactly one of an account or a search query. Only public posts are read.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Company CIK (10 digits)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Contact email (sent to the SEC)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Search query</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Publisher site</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Language and region</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Search query</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Series ID (e.g. DFF)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Latitude</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Longitude</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Location ID</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Country code (ISO 3, e.g. VNM)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">YouTube targets</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Video category ID (optional)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Podcast HTTPS feed URL</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Subreddit</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Public Bluesky handle or DID</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Public Telegram channel</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Mastodon instance URL (https)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Account (for example Mastodon@mastodon.social)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Hashtag (instead of an account)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">X account (without @)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Recent-search query</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">arXiv category</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Hugging Face author</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">History horizon (days)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">0</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">GitHub owner</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">GitHub repository</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Symbols (up to 5)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Provider currency code</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Exchange IANA timezone</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Latitude</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Longitude</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Open-Meteo timezone</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Hourly metrics (comma-separated)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div></div></div>

[sources/provider-scope.tsx:92-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-scope.tsx#L92-L100) [sources/provider-scope.tsx:101-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-scope.tsx#L101-L108)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Company CIK (10 digits) | text | — | — |
| Contact email (sent to the SEC) | text | — | — |
| Search query | text | — | — |
| Publisher site | select | — | — |
| Language and region | select | — | — |
| Search query | text | — | — |
| Series ID (e.g. DFF) | text | — | — |
| Latitude | text | — | — |
| Longitude | text | — | — |
| Location ID | text | — | — |
| Country code (ISO 3, e.g. VNM) | text | — | — |
| YouTube targets | select | — | — |
| Video category ID (optional) | text | — | — |
| Podcast HTTPS feed URL | text | — | — |
| Subreddit | text | — | — |
| Public Bluesky handle or DID | text | — | — |
| Public Telegram channel | text | — | — |
| Mastodon instance URL (https) | text | — | — |
| Account (for example Mastodon@mastodon.social) | text | — | — |
| Hashtag (instead of an account) | text | — | — |
| X account (without @) | text | — | — |
| Recent-search query | text | — | — |
| arXiv category | text | — | — |
| Hugging Face author | text | — | — |
| History horizon (days) | number | — | — |
| GitHub owner | text | — | — |
| GitHub repository | text | — | — |
| Symbols (up to 5) | text | — | — |
| Provider currency code | text | — | — |
| Exchange IANA timezone | text | — | — |
| Latitude | text | — | — |
| Longitude | text | — | — |
| Open-Meteo timezone | text | — | — |
| Hourly metrics (comma-separated) | text | — | — |

### N 8 n settings workspace

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>N 8 n settings workspace</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Connection to Umwelt-OS</div><div style="font-weight:700;margin:4px 0">Running on n8n</div><div style="font-weight:700;margin:4px 0">Workflows</div><div style="font-size:12px;opacity:.7">Changing or removing the webhook token means setting up your existing workflows again; until then they keep using the old token.</div><div style="font-size:12px;opacity:.7">Your sources collect through workflows that run on n8n. Check how each one is doing and set up the server below.</div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Enable n8n integration</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Service URL</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">API key</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Webhook token</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Collect now</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Deactivate</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Test connection</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Copy</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="font-size:11px;opacity:.7">+2 more</span></div></div></div>

[settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555) [settings/n8n-settings.tsx:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L202-L202)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Enable n8n integration | checkbox | — | — |
| Service URL | text | — | — |
| API key | text | — | — |
| Webhook token | text | — | — |
| Collect now | button (primary) | — | UC-CON2-17 |
| Deactivate | button | — | UC-CON2-06 |
| Test connection | button | `test.isPending` | — |
| Copy | button | — | — |
| Retry | button | — | — |
| Cancel | button | `disabled={saving \|\| !dirty}` | — |
| Save | button | `disabled={saving \|\| !dirty}` | — |
| Test workflow service connection from draft settings | button | — | UC-SET-05 |

### Validate row

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Validate row</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Provider history is bounded by the described response window. Older unavailable items and unseen edits are not reconstructed.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Items path</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Record ID field</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Title field</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Content field</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Updated field</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Validate draft</span></div></div></div>

[connector-editor/connect-choose-steps.tsx:128-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-editor/connect-choose-steps.tsx#L128-L136) [connector-editor/connect-choose-steps.tsx:139-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-editor/connect-choose-steps.tsx#L139-L147)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Items path | text | — | — |
| Record ID field | text | — | — |
| Title field | text | — | — |
| Content field | text | — | — |
| Updated field | text | — | — |
| Validate draft | button (primary) | `disabled={locked}` | UC-CON2-19 |

### Provider terms

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Provider terms</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Setup guide</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Deployment use</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>I have read the provider terms for this version and declare the use above.</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Acknowledge terms</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Test connection</span></div></div></div>

[sources/provider-guide.tsx:268-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-guide.tsx#L268-L338) [sources/provider-guide.tsx:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-guide.tsx#L308-L308)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Deployment use | select | — | — |
| I have read the provider terms for this version and declare the use above. | checkbox | — | — |
| Acknowledge terms | button (primary) | `disabled \|\| save.isPending \|\| !declared \|\| !read \|\| !version` | UC-CON2-01 |
| Test connection | button | `!onTest \|\| testBusy` | — |

## Rules

The business rules of this feature are listed in [Business Rules: External data source collection and connectors](fn-rules--cap-1867d346): 2 validation [connectors/oauth_routes.py:704-709](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L704-L709) [connectors/oauth_routes.py:687-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L687-L688).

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
