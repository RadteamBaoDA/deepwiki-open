# External data source connectors and ingestion

## What It Is For

The feature lets a workspace gather information from outside providers and bring it into the owner's own knowledge space. Scheduled collection feeds that information into the knowledge module, which remains the authoritative record for graph data. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)

```mermaid
flowchart LR
  u1["DELETE / source_id /credentials/provide…"]
  a1("Signed-in user")
  e1[("ConnectorRestCredential")]
  e2[("AuthSession , Owner")]
  e3[("ReplayHead , ReplayRecord")]
  u2["GET /api/v1/connectors/oauth/google/cal…"]
  a2("User with account write and workspace w…")
  e4[("ConnectorOAuthAttempt")]
  e5[("AuthSession , ConnectorOAuthGrant")]
  e6[("ConnectorOAuthGrant")]
  u3["GET /api/v1/connectors/oauth/reddit/cal…"]
  e7[("AuthSession")]
  e8[("ConnectorOAuthGrant")]
  u4["GET /api/v1/connectors/ source_id /oaut…"]
  a3("User with workspace read access")
  u5["GET /api/v1/connectors/ source_id /oaut…"]
  u6["GET /github/oauth/callback GithubOAuthA…"]
  e9[("GithubOAuthAttempt")]
  e10[("GithubOAuthOperation")]
  e11[("GithubOAuthCoordinator")]
  e12[("GithubOAuthGrant")]
  u7["GET /n8n/workflows ConnectorProvisioning"]
  a4("External client")
  e13[("ConnectorSchedule")]
  u8["Trigger an automation through an inboun…"]
  e14[("AutomationTrigger")]
  e15[("ModuleLifecycleRecord")]
  u9["Collect external source data on request"]
  e16[("ConnectorAdmissionSlot")]
  e17[("AISettingsRecord , AuthSession , Owner")]
  u10["POST /api/v1/system/graph/reconcile Gra…"]
  a5("User with workspace write access")
  e18[("GraphReconcileMember , GraphReconcileRun")]
  u11["POST /github/oauth/callback/ source_id…"]
  e19[("GithubOAuthCoordinator , GithubOAuthGra…")]
  u12["POST /github/oauth/callback/ source_id…"]
  e20[("ReplayHead")]
  e21[("AuthSession , ConnectorProvisioning , O…")]
  e22[("ReplayRecord")]
  a1 --> u1
  u1 -->|"D"| e1
  u1 -.->|"R"| e2
  u1 -->|"U"| e3
  a2 --> u2
  u2 -->|"U"| e4
  u2 -.->|"R"| e5
  u2 -.->|"R"| e2
  u2 -->|"U"| e6
  u2 -->|"U"| e3
  a2 --> u3
  u3 -.->|"R"| e7
  u3 -->|"U"| e4
  u3 -->|"C"| e8
  u3 -.->|"R"| e2
  u3 -->|"U"| e3
  a3 --> u4
  u4 -->|"U"| e8
  u4 -.->|"R"| e2
  u4 -->|"U"| e3
  a3 --> u5
  a1 --> u6
  u6 -->|"U"| e9
  u6 -->|"C/U"| e10
  u6 -.->|"R"| e2
  u6 -->|"U"| e11
  u6 -->|"U"| e12
  u6 -->|"U"| e3
  a4 --> u7
  u7 -.->|"R"| e13
  a1 --> u8
  u8 -->|"C"| e14
  u8 -.->|"R"| e15
  u8 -.->|"R"| e2
  u8 -->|"U"| e3
  a1 --> u9
  u9 -->|"U"| e16
  u9 -.->|"R"| e17
  u9 -->|"U"| e3
  a5 --> u10
  u10 -.->|"R"| e2
  u10 -->|"C"| e18
  u10 -->|"U"| e3
  a1 --> u11
  u11 -->|"C/U"| e10
  u11 -.->|"R"| e2
  u11 -->|"U"| e19
  u11 -->|"U"| e3
  a1 --> u12
  u12 -->|"C/U"| e20
  u12 -.->|"R"| e21
  u12 -->|"U"| e22
```

[_routes/activation.py:702-703](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L702-L703) [connectors/oauth_routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L583-L584)

> 23 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- Timer
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-REP-24 | DELETE /{source_id}/credentials/provider ConnectorRestCredential | The system deletes ConnectorRestCredential. | DELETE /{source_id}/credentials/provider | [Open](fn-uc--UC-REP-24) [_routes/activation.py:702-703](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L702-L703) |
| UC-REP-08 | GET /api/v1/connectors/oauth/google/callback ConnectorOAuthAttempt |  | GET /api/v1/connectors/oauth/google/callback | [Open](fn-uc--UC-REP-08) [connectors/oauth_routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L583-L584) |
| UC-REP-09 | GET /api/v1/connectors/oauth/reddit/callback ConnectorOAuthAttempt |  | GET /api/v1/connectors/oauth/reddit/callback | [Open](fn-uc--UC-REP-09) [connectors/reddit_oauth_routes.py:505-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L505-L506) |
| UC-REP-15 | GET /api/v1/connectors/{source_id}/oauth/google/{provider}/resources ConnectorOAuthGrant | The system updates ConnectorOAuthGrant. | GET /api/v1/connectors/{source_id}/oauth/google/{provider}/resources | [Open](fn-uc--UC-REP-15) [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) |
| UC-REP-21 | GET /api/v1/connectors/{source_id}/oauth/reddit/status ConnectorOAuthGrant | The system checks that the request does not break this rule: Reddit connector source not found. | GET /api/v1/connectors/{source_id}/oauth/reddit/status | below [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652) |
| UC-REP-07 | GET /github/oauth/callback GithubOAuthAttempt | The system updates GithubOAuthAttempt. | GET /github/oauth/callback | [Open](fn-uc--UC-REP-07) [_routes/oauth.py:1192-1193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L1192-L1193) |
| UC-REP-17 | GET /n8n/workflows connector provisioning | The system reads ConnectorSchedule. | GET /n8n/workflows | below [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771) |
| UC-REP-19 | Trigger an automation through an inbound webhook |  | POST /api/v1/automations/inbound/{alias} | [Open](fn-uc--UC-REP-19) [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366) |
| UC-REP-06 | Collect external source data on request | The system updates Connector Admission Slot. | POST /api/v1/connectors/sources/{source_id}/mcp-collect | [Open](fn-uc--UC-REP-06) [connectors/routes.py:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L331-L332) |
| UC-REP-20 | POST /api/v1/system/graph/reconcile Graph Reconcile Run | The system creates Graph Reconcile Member, Graph Reconcile Run. | POST /api/v1/system/graph/reconcile | [Open](fn-uc--UC-REP-20) [temporal/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L62-L63) |
| UC-REP-23 | POST /github/oauth/callback/{source_id}/github/oauth/refresh GithubOAuthGrant | The system updates GitHub Authorization Coordinator, GithubOAuthGrant, github o auth operation. | POST /github/oauth/callback/{source_id}/github/oauth/refresh | [Open](fn-uc--UC-REP-23) [_routes/oauth.py:515-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L515-L516) |
| UC-REP-35 | POST /github/oauth/callback/{source_id}/github/oauth/start replay head | The system creates replay head. | POST /github/oauth/callback/{source_id}/github/oauth/start | [Open](fn-uc--UC-REP-35) [_routes/oauth.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L52-L53) |
| UC-REP-04 | POST /github/oauth/callback/{source_id}/github/reconcile/reconnect GithubOAuthGrant | The system updates GithubOAuthGrant. | POST /github/oauth/callback/{source_id}/github/reconcile/reconnect | [Open](fn-uc--UC-REP-04) [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417) |
| UC-REP-05 | Activate data source | The system creates/updates ConnectorSchedule. | POST /{source_id}/activate | [Open](fn-uc--UC-REP-05) [_routes/activation.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L71-L72) |
| UC-REP-34 | POST /{source_id}/backend-transition replay head | The system creates replay head. | POST /{source_id}/backend-transition | [Open](fn-uc--UC-REP-34) [_routes/activation.py:1017-1018](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1017-L1018) |
| UC-REP-25 | POST /{source_id}/backend-transition/resolve replay head | The system creates replay head. | POST /{source_id}/backend-transition/resolve | [Open](fn-uc--UC-REP-25) [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) |
| UC-REP-10 | POST /{source_id}/deactivate replay head | The system creates replay head. | POST /{source_id}/deactivate | [Open](fn-uc--UC-REP-10) [_routes/activation.py:612-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L612-L613) |
| UC-REP-27 | Disconnect GitHub source | The system creates/updates GitHub Authorization Coordinator. | POST /{source_id}/github/disconnect | [Open](fn-uc--UC-REP-27) [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) |
| UC-REP-26 | Record operator review of provider terms | The system updates ConnectorProviderTerms. | PUT /api/v1/connectors/sources/{workspace_id}/{source_id}/terms-review | [Open](fn-uc--UC-REP-26) [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) |
| UC-REP-18 | Update the workflow configuration of a data source | The system creates replay head. | PUT /n8n/workflows/{source_id}/configuration | [Open](fn-uc--UC-REP-18) [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) |
| UC-REP-22 | PUT /{source_id}/credentials/native-rest ConnectorRestCredential | The system creates/updates ConnectorRestCredential. | PUT /{source_id}/credentials/native-rest | [Open](fn-uc--UC-REP-22) [_routes/activation.py:1196-1197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1196-L1197) |
| UC-REP-29 | Start agent run replay head | The system creates replay head. | Visitor starts "Start agent run replay head" on Use chat send handle send | [Open](fn-uc--UC-REP-29) [agents/api.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L58-L58) |
| UC-REP-11 | Connect a source |  | User with workspace write access chooses "Connect a source" on Builtin pick step | [Open](fn-uc--UC-REP-11) [sources/api.ts:1137-1137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1137-L1137) |
| UC-REP-13 | Disconnect Google account | The system creates replay head. | User with account write and workspace write access chooses "Disconnect Google" on Google connect | [Open](fn-uc--UC-REP-13) [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) |
| UC-REP-30 | Connect an API | The system creates ConnectorOAuthAttempt. | User with account write and workspace write access chooses "Connect an API" on Source list | below [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-REP-31 | Connect Google account | The system creates ConnectorOAuthAttempt. | User with account write and workspace write access chooses "Connect Google" on Google connect | below [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-REP-32 | Add source | Connect a new external data source to the workspace through a provider authorization attempt. | User with account write and workspace write access chooses "Add source" on Datasource picker | below [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-REP-14 | Disconnect Reddit connection | The system updates ConnectorOAuthGrant. | User with account write and workspace write access chooses "Disconnect Reddit" on Reddit connect | [Open](fn-uc--UC-REP-14) [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840) |
| UC-REP-33 | Connect Reddit account | The system creates ConnectorOAuthAttempt. | User with account write and workspace write access chooses "Connect Reddit" on Reddit connect | below [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823) |
| UC-REP-02 | accept plan replay head (Proposal review) | The system creates replay head. | User with workspace write access starts "accept plan replay head (Proposal review)" on Proposal review | [Open](fn-uc--UC-REP-02) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-03 | Create a new goal | The system creates replay head. | User with workspace write access chooses "New goal" on Goals gadget | [Open](fn-uc--UC-REP-03) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-12 | Disable MCP connection |  | User (not determined) chooses "Disable" on Settings mcp page | [Open](fn-uc--UC-REP-12) [sources/mcp-api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L144-L144) |
| UC-REP-16 | Enable replay head | The system creates replay head. | User (not determined) chooses "Enable" on Settings mcp page | [Open](fn-uc--UC-REP-16) [sources/mcp-api.ts:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L140-L140) |
| UC-REP-28 | Save MCP collection configuration |  | User with workspace write access submits the screen | [Open](fn-uc--UC-REP-28) [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) |
| UC-REP-01 | Resume ConnectorProviderTerms | The system creates/updates ConnectorProviderTerms. | OwnerWrite chooses "Resume" on Builtin pick step | [Open](fn-uc--UC-REP-01) [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95) |

### UC-REP-21: GET /api/v1/connectors/{source_id}/oauth/reddit/status ConnectorOAuthGrant

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REP-21 | The system checks that the request does not break this rule: Reddit connector source not found. | User with workspace read access | GET /api/v1/connectors/{source_id}/oauth/reddit/status | confirmed [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652) |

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
  s1-->>a1: Reddit connector source not found
  end
  Note over s1: 1 more exceptions: see table
```

[connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)

#### Preconditions

- Requires account, workspace read. [connectors/reddit_oauth_routes.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L656-L656) [connectors/reddit_oauth_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L657-L657)

#### Main Flow

1. User with workspace read access calls GET /api/v1/connectors/{source_id}/oauth/reddit/status. [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
2. The system checks that the source identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Workspace owner required. [connectors/reddit_oauth_routes.py:660-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L660-L661)
4. The system checks that the request does not break this rule: Reddit connector source not found. [connectors/reddit_oauth_routes.py:672-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L672-L673)
5. The system checks that the request does not break this rule: Reddit connector source not found. [connectors/reddit_oauth_routes.py:677-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L677-L682)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [connectors/reddit_oauth_routes.py:660-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L660-L661) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E2 | Rejected with "Reddit connector source not found" when the source is missing or is not a Reddit source [connectors/reddit_oauth_routes.py:672-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L672-L673) | Reddit connector source not found |  | [BR-REP-263](fn-rules--cap-323e93ee) |
| E3 | Rejected with "Reddit connector source not found" when the existing Reddit grant belongs to a different provider, workspace, or owner than the owner's status request [connectors/reddit_oauth_routes.py:677-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L677-L682) | Reddit connector source not found |  | [BR-REP-110](fn-rules--cap-323e93ee) |


#### Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-REP-110](fn-rules--cap-323e93ee), [BR-REP-263](fn-rules--cap-323e93ee) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)

#### Test Scenarios

- [Test Scenarios: External data source connectors and ingestion](fn-tests--cap-323e93ee) [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)



### UC-REP-17: GET /n8n/workflows connector provisioning

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REP-17 | The system reads ConnectorSchedule. | External client | GET /n8n/workflows | confirmed [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  participant d1 as Data ConnectorSchedule
  a1->>s1: GET /n8n/workflows ConnectorProvisioning
  s1->>s1: validates the request
  s1->>s1: checks scope role
  s1->>d1: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: Workspace owner required
  end
```

[_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)

#### Main Flow

1. An external client sends a request to list workflows. [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)
2. The system checks that the identifier and the terms version match the required formats. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
3. The system checks that the request does not break this rule: Workspace owner required. [_routes/config.py:782-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L782-L783)
4. The system reads the connector schedule records. [_routes/config.py:805-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L805-L809)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [_routes/config.py:782-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L782-L783) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |


#### Business Rules

[BR-AUT-209](fn-rules--cap-5fb87755), [BR-CONN-71](fn-rules--cap-6ca3832b), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-4325](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-626](fn-rules--cap-gen), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-165](fn-rules--cap-9056fbe1), [BR-REP-377](fn-rules--cap-323e93ee) [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463) [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)

#### Test Scenarios

- [Test Scenarios: External data source connectors and ingestion](fn-tests--cap-323e93ee) [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)



### UC-REP-30: Connect an API

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REP-30 | The system creates ConnectorOAuthAttempt. | User with account write and workspace write access | User with account write and workspace write access chooses "Connect an API" on Source list | inferred [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |

- Side effects (conditional): replay head, ReplayRecord [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

> Note: +23 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Source list
  participant s1 as System
  participant d1 as Data AuthSession , ConnectorOAuthGrant…
  participant d2 as Data ConnectorOAuthAttempt
  participant d3 as Data ReplayHead , ReplayRecord
  a1->>u1: Connect an API
  u1->>s1: Connect an API
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: creates
  opt may writes ReplayHead , Replay…
  s1->>d3: writes
  end
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Google connector authorization is unava…
  end
  break rejected
  s1-->>u1: Connector provider not found
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Preconditions

- Requires account write, workspace write. [connectors/oauth_routes.py:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L335-L335) [connectors/oauth_routes.py:336-336](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L336-L336)

#### Main Flow

1. The user with account write and workspace write access chooses Connect an API on the Source list. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
2. The system checks that the connector provider is recognized, that a session digest is present, that the GitHub source configuration has not changed, and that connector credential ownership has not changed, and asks the user to reload before connecting if any of these checks fail. [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67)
3. The system reads Login session, ConnectorOAuthGrant, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates a connector OAuth attempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
5. The system calculates the excess, the final sequence, and the floor target. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Google connector authorization is unavailable" (condition: missing client id/secret/key, bad callback scheme, path, query, fragment, credentials, origin mismatch, or non-https outside dev) [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158) | Google connector authorization is unavailable |  | [BR-REP-141](fn-rules--cap-323e93ee) |
| E3 | Rejected with "Connector provider not found" when the provider is not one of the configured provider scopes [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342) | Connector provider not found |  | [BR-REP-218](fn-rules--cap-323e93ee) |
| E4 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E6 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E14 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E15 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E16 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E17 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E18 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E19 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E21 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E25 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |


#### Postconditions

- The system creates a connector OAuth attempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
- The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-179](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REP-111](fn-rules--cap-323e93ee), [BR-REP-14](fn-rules--cap-323e93ee), [BR-REP-141](fn-rules--cap-323e93ee), [BR-REP-218](fn-rules--cap-323e93ee), [BR-REP-231](fn-rules--cap-323e93ee), [BR-REP-272](fn-rules--cap-323e93ee), [BR-REP-310](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)

#### Test Scenarios

- [Test Scenarios: External data source connectors and ingestion](fn-tests--cap-323e93ee) [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Open Questions

- +23 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)



### UC-REP-31: Connect Google account

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REP-31 | The system creates ConnectorOAuthAttempt. | User with account write and workspace write access | User with account write and workspace write access chooses "Connect Google" on Google connect | inferred [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |

- Side effects (conditional): replay head, ReplayRecord [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

> Note: +23 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Google connect
  participant s1 as System
  participant d1 as Data AuthSession , ConnectorOAuthGrant…
  participant d2 as Data ConnectorOAuthAttempt
  participant d3 as Data ReplayHead , ReplayRecord
  a1->>u1: Connect Google
  u1->>s1: Connect Google account
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: creates
  opt may writes ReplayHead , Replay…
  s1->>d3: writes
  end
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Google connector authorization is unava…
  end
  break rejected
  s1-->>u1: Connector provider not found
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Preconditions

- Requires account write, workspace write. [connectors/oauth_routes.py:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L335-L335) [connectors/oauth_routes.py:336-336](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L336-L336)

#### Main Flow

1. The user with account write and workspace write access chooses Connect Google on the Google connect screen. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
2. The system checks that the connector provider is found, that a session digest is present, that the GitHub source configuration has not changed, and that connector credential ownership has not changed, and asks the user to reload before connecting. [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67)
3. The system reads Login session, ConnectorOAuthGrant, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates a Google connector authorization attempt. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
5. The system calculates the excess, the final sequence, and the floor target. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Google connector authorization is unavailable" (condition: missing client id/secret/key, bad callback scheme, path, query, fragment, credentials, origin mismatch, or non-https outside dev) [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158) | Google connector authorization is unavailable |  | [BR-REP-141](fn-rules--cap-323e93ee) |
| E3 | Rejected with "Connector provider not found" when the provider is not one of the configured provider scopes [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342) | Connector provider not found |  | [BR-REP-218](fn-rules--cap-323e93ee) |
| E4 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E6 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E14 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E15 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E16 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E17 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E18 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E19 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E21 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E25 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |


#### Postconditions

- The system creates a Google connector authorization attempt. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
- The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-179](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REP-111](fn-rules--cap-323e93ee), [BR-REP-14](fn-rules--cap-323e93ee), [BR-REP-141](fn-rules--cap-323e93ee), [BR-REP-218](fn-rules--cap-323e93ee), [BR-REP-231](fn-rules--cap-323e93ee), [BR-REP-272](fn-rules--cap-323e93ee), [BR-REP-310](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)

#### Test Scenarios

- [Test Scenarios: External data source connectors and ingestion](fn-tests--cap-323e93ee) [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Open Questions

- +23 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)



### UC-REP-32: Add source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REP-32 | Connect a new external data source to the workspace through a provider authorization attempt. | User with account write and workspace write access | User with account write and workspace write access chooses "Add source" on Datasource picker | inferred [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |

- Side effects (conditional): replay head, ReplayRecord [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

> Note: +23 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Datasource picker
  participant s1 as System
  participant d1 as Data AuthSession , ConnectorOAuthGrant…
  participant d2 as Data ConnectorOAuthAttempt
  participant d3 as Data ReplayHead , ReplayRecord
  a1->>u1: Add source
  u1->>s1: Add source
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: creates
  opt may writes ReplayHead , Replay…
  s1->>d3: writes
  end
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Google connector authorization is unava…
  end
  break rejected
  s1-->>u1: Connector provider not found
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Preconditions

- Requires account write, workspace write. [connectors/oauth_routes.py:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L335-L335) [connectors/oauth_routes.py:336-336](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L336-L336)

#### Main Flow

1. The User with account write and workspace write access chooses Add source from the Datasource picker. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
2. The system checks that the connector provider exists, that a session digest is present, that the GitHub source configuration has not changed, and that connector credential ownership has not changed, and asks the user to reload before connecting if any check fails. [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67)
3. The system reads Login session, ConnectorOAuthGrant, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates a connector OAuth attempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
5. The system calculates the excess value for the final sequence, rounded down. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Google connector authorization is unavailable" (condition: missing client id/secret/key, bad callback scheme, path, query, fragment, credentials, origin mismatch, or non-https outside dev) [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158) | Google connector authorization is unavailable |  | [BR-REP-141](fn-rules--cap-323e93ee) |
| E3 | Rejected with "Connector provider not found" when the provider is not one of the configured provider scopes [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342) | Connector provider not found |  | [BR-REP-218](fn-rules--cap-323e93ee) |
| E4 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E6 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E14 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E15 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E16 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E17 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E18 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E19 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E21 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E25 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |


#### Postconditions

- The system creates a connector OAuth attempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
- The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-179](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REP-111](fn-rules--cap-323e93ee), [BR-REP-14](fn-rules--cap-323e93ee), [BR-REP-141](fn-rules--cap-323e93ee), [BR-REP-218](fn-rules--cap-323e93ee), [BR-REP-231](fn-rules--cap-323e93ee), [BR-REP-272](fn-rules--cap-323e93ee), [BR-REP-310](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)

#### Test Scenarios

- [Test Scenarios: External data source connectors and ingestion](fn-tests--cap-323e93ee) [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Open Questions

- +23 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)



### UC-REP-33: Connect Reddit account

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REP-33 | The system creates ConnectorOAuthAttempt. | User with account write and workspace write access | User with account write and workspace write access chooses "Connect Reddit" on Reddit connect | inferred [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823) |

- Side effects (conditional): replay head, ReplayRecord [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

> Note: +22 more in the rule catalogue [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Reddit connect
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data ConnectorOAuthAttempt
  participant d3 as Data ReplayHead , ReplayRecord
  a1->>u1: Connect Reddit
  u1->>s1: Connect Reddit account
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: creates
  opt may writes ReplayHead , Replay…
  s1->>d3: writes
  end
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Reddit connector authorization is unava…
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 21 more exceptions: see table
```

[sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

#### Preconditions

- Requires account write, workspace write. [connectors/reddit_oauth_routes.py:441-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L441-L441) [connectors/reddit_oauth_routes.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L442-L442)

#### Main Flow

1. The user with account write and workspace write access chooses Connect Reddit on the Reddit connect screen to start the Reddit sign-in attempt. [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
2. The system checks that a session digest is present and that connector configuration and credential ownership have not changed, and the user must reload before connecting if either has changed. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [connectors/reddit_oauth_routes.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L63-L63)
3. The system reads Login session, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates a Reddit connector authorization attempt record. [connectors/reddit_oauth_routes.py:496-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L496-L496)
5. The system calculates the excess, the final sequence, and the floor value for the connection state. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Reddit connector authorization is unavailable" when the Reddit client identifier or client secret is missing, the credential encryption key is missing, the callback scheme is neither http nor https, the callback has no host, the callback path is not the expected callback path, the callback has a query, fragment, username or password, the callback origin differs from the public origin, or the callback is not https outside development [connectors/reddit_oauth_routes.py:130-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L130-L144) | Reddit connector authorization is unavailable |  | [BR-REP-221](fn-rules--cap-323e93ee) |
| E3 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace owner required" when _owner.role is not "owner" [connectors/reddit_oauth_routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L355-L356) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E9 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E12 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E13 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E14 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E15 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E16 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E17 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E18 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E19 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E24 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace not found" when the workspace owner user id differs from the discovered owner id, the workspace is not the default, the owner account is None, the owner account default workspace id differs from the workspace id, the owner membership is None, the owner membership role is not "owner", the owner membership owner user id differs from the discovered owner id, the owner membership revision is zero or less, or the actor membership is None [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) | Workspace not found |  | [BR-GEN-3948](fn-rules--cap-gen) |


#### Postconditions

- The system creates a Reddit connector authorization attempt record. [connectors/reddit_oauth_routes.py:496-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L496-L496)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-179](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REP-109](fn-rules--cap-323e93ee), [BR-REP-14](fn-rules--cap-323e93ee), [BR-REP-221](fn-rules--cap-323e93ee), [BR-REP-262](fn-rules--cap-323e93ee), [BR-REP-272](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)

#### Test Scenarios

- [Test Scenarios: External data source connectors and ingestion](fn-tests--cap-323e93ee) [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

#### Open Questions

- +22 more in the rule catalogue [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)



## Screens

| Screen | Route |
|---|---|
| Connector wizard [sources/source-wizard.tsx:373-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-wizard.tsx#L373-L407) | — |
| Reddit connect  | — |
| Builtin pick step [sources/builtin-sources.tsx:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L370-L371) | — |

### Reddit connect

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Reddit connect</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Leave blank to keep the saved credential. Replacement is held in memory until activation.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Bearer token</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Bot token action</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Telegram bot token</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Authentication</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Header name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Provider credential</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Connect Reddit</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Connect Google</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Disconnect Google</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Disconnect Reddit</span></div></div></div>

[sources/connector-connect-sections.tsx:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-connect-sections.tsx#L112-L112) [sources/connector-connect-sections.tsx:162-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-connect-sections.tsx#L162-L162)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Bearer token | password | — | — |
| Bot token action | select | — | — |
| Telegram bot token | password | — | — |
| Authentication | select | — | — |
| Header name | text | — | — |
| Provider credential | password | — | — |
| Connect Reddit | button (primary) | — | UC-REP-33 |
| Connect Google | button | `locked \|\| !sourceId \|\| dirty \|\| revision < 1` | — |
| Disconnect Google | button | — | — |
| Disconnect Reddit | button | — | [UC-REP-14](fn-uc--UC-REP-14) |

### Builtin pick step

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Builtin pick step</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Save and test fetch</div><div style="font-size:12px;opacity:.7">Confirm the provider terms and declare how you use the data. A test fetch runs next.</div><div style="font-size:12px;opacity:.7">Pick the built-in source to add. Sources already added are disabled; resume them from the table.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Deployment use</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Data tracking mode</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Resume</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Connect a source</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Clear filter</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Try again</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Done</span></div></div></div>

[sources/builtin-sources.tsx:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L370-L371) [sources/builtin-sources.tsx:210-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L210-L212)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Deployment use | select | — | — |
| Data tracking mode | select | — | — |
| Resume | button (primary) | `busyId !== null` | [UC-REP-01](fn-uc--UC-REP-01) |
| Connect a source | button | — | UC-CON2-15 |
| Clear filter | button | — | UC-AUT2-06 |
| Retry | button | — | — |
| Try again | button | — | — |
| Done | button | `verified` | — |

### Connector wizard

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Connector wizard</span></div><div style="padding:12px"><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Done</span></div></div></div>

[sources/source-wizard.tsx:373-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-wizard.tsx#L373-L407) [sources/source-wizard.tsx:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-wizard.tsx#L384-L384)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Done | button | — | — |

## Data

```mermaid
erDiagram
  e1["AuthSession"] {
    str token_hash
    int owner_id
    str csrf_hash
    datetime created_at
    datetime reauthenticated_at
    datetime expires_at
    datetime last_seen_at
  }
  e2["AutomationTrigger"] {
    UUID workspace_id
    UUID id
    int owner_id
    str trigger_type
    str event_key
    dictstr payload
    UUID document_id
    str status "state"
  }
  e3["ConnectorAdmissionSlot"] {
    int slot_id
    UUID occupied_request_id
    UUID workspace_id
    UUID admission_token
    str lease_kind
    UUID source_owner_id
    datetime expires_at
  }
  e4["ConnectorProvisioning"] {
    UUID source_id
    int source_generation
    int desired_revision
    int applied_revision
    dictstr desired_configuration
    str workflow_id
    str workflow_name
    str transition_phase "state"
  }
  e5["GithubOAuthCoordinator"] {
    int owner_id
    UUID operation_id
    str error_code
    str state "state"
    datetime updated_at
  }
  e6["GithubOAuthOperation"] {
    UUID workspace_id
    UUID operation_id
    int owner_id
    str operation_kind
    UUID source_id
    int source_generation
    int configuration_revision
    str state "state"
  }
  e7["GraphReconcileMember"] {
    UUID workspace_id
    UUID run_id
    UUID mapping_id
    int desired_revision
    str desired_digest
    bool tombstoned
  }
  e8["GraphReconcileRun"] {
    UUID workspace_id
    int actor_user_id
    UUID id
    dictstr scope
    UUID upper_mapping_id
    UUID cursor
    str status "state"
    int scanned
  }
  e9["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e10["ReplayHead"] {
    UUID workspace_id
    int user_id
    UUID epoch
    int sequence
    int floor_sequence
    datetime updated_at
  }
  e1 }o--|| e9 : "owner"
  %% {
  e2 }o--|| e9 : "owner"
  %% {
  e5 }o--|| e9 : "owner"
  %% {
  e6 }o--|| e9 : "owner"
  %% {
```

[auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [automations/models.py:100-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L100-L159)

## Rules

The business rules of this feature are listed in [Business Rules: External data source connectors and ingestion](fn-rules--cap-323e93ee): 293 validation, 79 state, 7 calculation, 10 integrity [_routes/common.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L131-L131) [automations/tools.py:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/tools.py#L83-L83).

## Traceability

| Use case | Code |
|---|---|
| UC-REP-24 | `remove_provider_credential` [_routes/activation.py:702-703](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L702-L703) |
| UC-REP-08 | `complete_google_authorization` [connectors/oauth_routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L583-L584) |
| UC-REP-09 | `complete_reddit_authorization` [connectors/reddit_oauth_routes.py:505-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L505-L506) |
| UC-REP-15 | `discover_google_source_resources` [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) |
| UC-REP-21 | `reddit_authorization_status` [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652) |
| UC-REP-07 | `complete_github_authorization` [_routes/oauth.py:1192-1193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L1192-L1193) |
| UC-REP-17 | `list_n8n_workflows` [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771) |
| UC-REP-19 | `receive_inbound_webhook` [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366) |
| UC-REP-06 | `collect_mcp_scheduled` [connectors/routes.py:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L331-L332) |
| UC-REP-20 | `reconcile` [temporal/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L62-L63) |
| UC-REP-23 | `refresh_github_authorization` [_routes/oauth.py:515-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L515-L516) |
| UC-REP-35 | `start_github_authorization` [_routes/oauth.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L52-L53) |
| UC-REP-04 | `acknowledge_github_reconnect` [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417) |
| UC-REP-05 | `activate_source` [_routes/activation.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L71-L72) |
| UC-REP-34 | `start_backend_transition` [_routes/activation.py:1017-1018](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1017-L1018) |
| UC-REP-25 | `resolve_backend_transition` [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) |
| UC-REP-10 | `deactivate_source` [_routes/activation.py:612-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L612-L613) |
| UC-REP-27 | `revoke_github_grant` [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) |
| UC-REP-26 | `review_provider_terms` [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) |
| UC-REP-18 | `put_configuration` [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) |
| UC-REP-22 | `reenter_native_rest_credential` [_routes/activation.py:1196-1197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1196-L1197) |
| UC-REP-29 | `startAgentRun` [agents/api.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L58-L58) |
| UC-REP-11 | `disableBuiltinSource` [sources/api.ts:1137-1137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1137-L1137) |
| UC-REP-13 | `disconnectGoogleOAuth` [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) |
| UC-REP-30 | `startGoogleOAuth` [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-REP-31 | `startGoogleOAuth` [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-REP-32 | `startGoogleOAuth` [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-REP-14 | `disconnectRedditOAuth` [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840) |
| UC-REP-33 | `startRedditOAuth` [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823) |
| UC-REP-02 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-03 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-12 | `disableMcpConnection` [sources/mcp-api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L144-L144) |
| UC-REP-16 | `enableMcpConnection` [sources/mcp-api.ts:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L140-L140) |
| UC-REP-28 | `saveMcpCollection` [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) |
| UC-REP-01 | `BuiltinResumeList.resume` [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95) |
