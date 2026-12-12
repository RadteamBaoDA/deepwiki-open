# External data source connector management

## What It Is For

The external data source connector management feature lets an owner connect outside accounts so that their content can be gathered into the workspace. [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) [_routes/oauth.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L52-L53) Each connection is authorized through the provider's sign-in flow, and the system records the outcome of each sign-in attempt. [connectors/oauth_routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L583-L584) [connectors/reddit_oauth_routes.py:505-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L505-L506) Owners can start GitHub authorization only after the system confirms their identity, session, workspace, and configuration. [_routes/oauth.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L52-L53) If a provider rejects a sign-in code, the system reports it as invalid instead of accepting the connection. [connectors/oauth_routes.py:612-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L612-L613) The feature also tracks the health of each connected source and reports when a source cannot be found. [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652) When an authorization needs renewing, the owner can refresh it, and the system updates the authorization status and the record of the refresh operation. [_routes/oauth.py:515-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L515-L516) Disconnecting a source is a full removal, and the system deletes the stored provider credentials and access grants tied to it. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840) Owners can schedule recurring collections, and the timing pattern must follow a fixed five-part format that uses only digits and a small set of symbols. [automations/schemas.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L64-L65) Collections can also be requested on demand, and the system updates the capacity slot used by each run. [connectors/routes.py:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L331-L332) The system reads the stored schedule when it presents the setup for a source. [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771) External clients can trigger an automation rule through a named inbound alias, which lets outside services start owner-defined workflows without direct access to the workspace. [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366) Every automation must contain at least one action before it can be saved. [automations/tools.py:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/tools.py#L83-L83) To keep collected content reliable, document version identifiers are limited to 100 characters and must be unique within a collection. [temporal/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/schemas.py#L30-L30) [temporal/schemas.py:47-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/schemas.py#L47-L48) Taken together, these controls let owners connect, schedule, monitor, and cleanly disconnect external sources while keeping access tightly controlled. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840)

## Who Uses It

- browser.owner_principal
- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-REP-24 | [Remove provider credential from connector source](fn-uc--UC-REP-24) | command | External client [_routes/activation.py:702-703](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L702-L703) |
| UC-REP-08 | [GET /api/v1/connectors/oauth/google/callback ConnectorOAuthAttempt](fn-uc--UC-REP-08) | command | External client [connectors/oauth_routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L583-L584) |
| UC-REP-09 | [GET /api/v1/connectors/oauth/reddit/callback ConnectorOAuthAttempt](fn-uc--UC-REP-09) | command | External client [connectors/reddit_oauth_routes.py:505-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L505-L506) |
| UC-REP-15 | [Discover Google resources for a connector source](fn-uc--UC-REP-15) | command | External client [connectors/oauth_routes.py:893-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L893-L894) |
| UC-REP-21 | GET /api/v1/connectors/{source_id}/oauth/reddit/status ConnectorOAuthGrant | command | External client [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652) |
| UC-REP-07 | [GET /github/oauth/callback GithubOAuthAttempt](fn-uc--UC-REP-07) | command | External client [_routes/oauth.py:1192-1193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L1192-L1193) |
| UC-REP-17 | GET /n8n/workflows Connector Setup | command | External client [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771) |
| UC-REP-19 | [Receive inbound automation webhook](fn-uc--UC-REP-19) | command | External client [automations/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L365-L366) |
| UC-REP-06 | [Collect content from an MCP source on request](fn-uc--UC-REP-06) | command | External client [connectors/routes.py:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L331-L332) |
| UC-REP-20 | [Reconcile graph state for one bounded scope](fn-uc--UC-REP-20) | command | External client [temporal/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L62-L63) |
| UC-REP-23 | [POST /github/oauth/callback/{source_id}/github/oauth/refresh GithubOAuthGrant](fn-uc--UC-REP-23) | command | External client [_routes/oauth.py:515-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L515-L516) |
| UC-REP-35 | [Start GitHub source authorization callback](fn-uc--UC-REP-35) | command | External client [_routes/oauth.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L52-L53) |
| UC-REP-04 | [Acknowledge GitHub reconnect reconciliation](fn-uc--UC-REP-04) | command | External client [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417) |
| UC-REP-05 | [Activate a connector source](fn-uc--UC-REP-05) | command | External client [_routes/activation.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L71-L72) |
| UC-REP-34 | [Transition a source backend](fn-uc--UC-REP-34) | command | External client [_routes/activation.py:1017-1018](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1017-L1018) |
| UC-REP-25 | [Resolve source backend transition](fn-uc--UC-REP-25) | command | External client [_routes/activation.py:1070-1079](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1070-L1079) |
| UC-REP-10 | [Deactivate a connected external data source](fn-uc--UC-REP-10) | command | External client [_routes/activation.py:612-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L612-L613) |
| UC-REP-27 | [POST /{source_id}/github/disconnect GitHub Authorization Status](fn-uc--UC-REP-27) | command | External client [_routes/peers.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L501-L502) |
| UC-REP-26 | [Record operator review of provider terms](fn-uc--UC-REP-26) | command | External client [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) |
| UC-REP-18 | [Save data source configuration](fn-uc--UC-REP-18) | command | OwnerWrite [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) |
| UC-REP-22 | [PUT /{source_id}/credentials/native-rest ConnectorRestCredential](fn-uc--UC-REP-22) | command | External client [_routes/activation.py:1196-1197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1196-L1197) |
| UC-REP-29 | [Start an agent run](fn-uc--UC-REP-29) | command | Any authenticated user [agents/api.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L58-L58) |
| UC-REP-11 | [Connect a source](fn-uc--UC-REP-11) | command | Any authenticated user [sources/api.ts:1137-1137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1137-L1137) |
| UC-REP-13 | [Disconnect Google](fn-uc--UC-REP-13) | command | Any authenticated user [sources/api.ts:797-798](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L797-L798) |
| UC-REP-30 | Connect an API source | command | Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-REP-31 | Connect Google connector to workspace | command | Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-REP-32 | Add external data source to workspace | command | Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-REP-14 | [Disconnect Reddit source](fn-uc--UC-REP-14) | command | Any authenticated user [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840) |
| UC-REP-33 | Connect Reddit | command | Any authenticated user [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823) |
| UC-REP-02 | [Accept a proposed plan for a replay head](fn-uc--UC-REP-02) | command | Any authenticated user [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-03 | [Create goal](fn-uc--UC-REP-03) | command | Any authenticated user [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-12 | [Disable an MCP connection](fn-uc--UC-REP-12) | command | Any authenticated user [sources/mcp-api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L144-L144) |
| UC-REP-16 | [Enable MCP connection](fn-uc--UC-REP-16) | command | Any authenticated user [sources/mcp-api.ts:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L140-L140) |
| UC-REP-28 | [Save MCP collection replay head](fn-uc--UC-REP-28) | command | Any authenticated user [sources/mcp-api.ts:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L157-L157) |
| UC-REP-01 | [Resume connector source](fn-uc--UC-REP-01) | command | OwnerWrite [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95) |

### UC-REP-21: GET /api/v1/connectors/{source_id}/oauth/reddit/status ConnectorOAuthGrant

#### Summary

- Id: UC-REP-21 [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
- Goal: The system checks that the request does not break this rule: Reddit connector source not found. [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
- Actors: External client [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
- Trigger: GET /api/v1/connectors/{source_id}/oauth/reddit/status [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
- Confidence: confirmed [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)

#### Preconditions

- Requires account, workspace read. [connectors/reddit_oauth_routes.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L656-L656) [connectors/reddit_oauth_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L657-L657)

#### Main Flow

1. External client calls GET /api/v1/connectors/{source_id}/oauth/reddit/status. [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
2. The system checks that the source identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Workspace owner required. [connectors/reddit_oauth_routes.py:660-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L660-L661)
4. The system looks up the connector source and confirms that it is a Reddit connector source. [connectors/reddit_oauth_routes.py:672-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L672-L673)
5. The system checks that the request does not break this rule: Reddit connector source not found. [connectors/reddit_oauth_routes.py:677-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L677-L682)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Workspace owner required". [connectors/reddit_oauth_routes.py:660-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L660-L661)
- If the source does not exist or is not a Reddit connector source, the request fails with "Reddit connector source not found". [connectors/reddit_oauth_routes.py:672-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L672-L673)
- If the condition is not met, the system shows "Reddit connector source not found". [connectors/reddit_oauth_routes.py:677-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L677-L682)

#### Business Rules

- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-REP-104: Rejected with "Reddit connector source not found" when the grant provider is not reddit, or its workspace differs from the scope workspace, or its owner differs from the owner [connectors/reddit_oauth_routes.py:677-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L677-L682)
- BR-REP-237: Rejected with "Reddit connector source not found" when the source is missing or its provider is not reddit [connectors/reddit_oauth_routes.py:672-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L672-L673)

#### Test Scenarios

- [Test Scenarios: External data source connector management](fn-tests--cap-323e93ee) [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)



### UC-REP-17: GET /n8n/workflows Connector Setup

#### Summary

- Id: UC-REP-17 [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)
- Goal: The system reads ConnectorSchedule. [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)
- Actors: External client [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)
- Trigger: GET /n8n/workflows [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)
- Confidence: confirmed [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)

#### Main Flow

1. External client calls GET /n8n/workflows. [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)
2. The system checks that the request identifier and the terms version match their required formats. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
3. The system checks that the request does not break this rule: Workspace owner required. [_routes/config.py:782-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L782-L783)
4. The system reads ConnectorSchedule. [_routes/config.py:805-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L805-L809)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Workspace owner required". [_routes/config.py:782-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L782-L783)

#### Business Rules

- BR-AUT-188: The condition of this rule could not be worded in business terms. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-CONN-70: The condition of this rule could not be worded in business terms. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3601: The condition of this rule could not be worded in business terms. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-626: Row terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GOA-04: Row citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-150: The condition of this rule could not be worded in business terms. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-349: The condition of this rule could not be worded in business terms. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)

#### Test Scenarios

- [Test Scenarios: External data source connector management](fn-tests--cap-323e93ee) [_routes/config.py:767-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L767-L771)



### UC-REP-30: Connect an API source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REP-30 [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Goal: Let an authenticated user connect an external data source to the workspace through a verified sign-in attempt. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Actors: Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Trigger: Any authenticated user chooses "Connect an API" on Source list [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Side effects (conditional): replay head, ReplayRecord [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Confidence: inferred [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Preconditions

- Requires account write, workspace write. [connectors/oauth_routes.py:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L335-L335) [connectors/oauth_routes.py:336-336](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L336-L336)

#### Main Flow

1. Any authenticated user chooses Connect an API on the Source list screen. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
2. The system checks that the connector provider is found, that a session digest is provided, that the GitHub source configuration has not changed, and that connector credential ownership has not changed, and asks the user to reload before connecting. [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67)
3. The system reads the Sign-in session, the ConnectorOAuthGrant, and the User account. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates a ConnectorOAuthAttempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
5. The system calculates the excess, final sequence, and floor values. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Google connector authorization is unavailable". [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- The request fails with Connector provider not found when the provider is not among the supported provider scopes. [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342)
- A valid workspace ID is required when the workspace ID is not a UUID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- A positive actor ID is required when the user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- A positive membership revision is required when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)
- Exact actor session must belong to the initial account set when more than two auth sessions exist, any session reference is invalid or outside the initial account set, or the actor session is missing. [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Connector source not found". [connectors/oauth_routes.py:315-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L315-L324)
- A GitHub source configuration changed is returned when the source generation or row revision differs from the expected values. [connectors/oauth_routes.py:349-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L349-L355)
- If the condition is not met, the system shows "Connector credential ownership changed; reload before connecting". [connectors/oauth_routes.py:359-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L359-L367)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- Replay draft principal does not match admission when any principal value differs from the replay draft. [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- Internal checks: BR-GEN-1199, BR-GEN-1292, BR-GEN-1377, BR-GEN-1394, BR-GEN-1439, BR-GEN-1440, BR-GEN-1451, BR-GEN-1495, BR-GEN-1559, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1756, BR-GEN-1799, BR-GEN-2013, BR-GEN-2113, BR-GEN-2123, BR-GEN-2254, BR-GEN-2457, BR-GEN-2907, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3135, BR-GEN-3138, BR-GEN-3211, BR-GEN-3225, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915, BR-GEN-921 [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)

#### Postconditions

- The system creates a ConnectorOAuthAttempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
- The system may create, delete, or update the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-179: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REP-105: Rejected with "Connector credential ownership changed; reload before connecting" when the grant exists and its provider differs from the given provider, or its workspace differs from the scope workspace, or its owner differs from the owner [connectors/oauth_routes.py:359-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L359-L367)
- BR-REP-132: Rejected with "Google connector authorization is unavailable" (condition: missing client id/secret/key, bad callback scheme, path, query, fragment, credentials, origin mismatch, or non-https outside dev) [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- BR-REP-14: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
- BR-REP-194: Rejected with "Connector provider not found" when the provider is not a configured Google provider [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342) [connectors/oauth_routes.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L916-L917)
- BR-REP-206: Rejected with "A GitHub source configuration changed" [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-REP-246: Rejected with "Connector configuration changed; reload before connecting" when the source generation differs from the expected source generation or the desired revision differs from the expected revision [connectors/reddit_oauth_routes.py:453-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L453-L459) [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-REP-282: Rejected with "Connector source not found" when the source is missing, its provider is not one with defined scopes, the requested provider is given and differs from the source provider, the source status is not among the allowed statuses, the source fence is missing, or the row is missing [connectors/oauth_routes.py:315-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L315-L324)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Source list [sources/source-list.tsx:411-446](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-list.tsx#L411-L446)

#### Test Scenarios

- [Test Scenarios: External data source connector management](fn-tests--cap-323e93ee) [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)



### UC-REP-31: Connect Google connector to workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REP-31 [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Goal: Let an authenticated user start a Google connection for a workspace source through a short-lived, session-bound attempt. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Actors: Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Trigger: Any authenticated user chooses "Connect Google" on Google connect [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Side effects (conditional): replay head, ReplayRecord [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Confidence: inferred [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Preconditions

- Requires account write, workspace write. [connectors/oauth_routes.py:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L335-L335) [connectors/oauth_routes.py:336-336](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L336-L336)

#### Main Flow

1. Any authenticated user chooses Connect Google on the Google connect screen. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
2. The system checks the connection preconditions: whether the connector provider is found, whether a session digest is required, whether a GitHub source configuration changed, whether connector credential ownership changed, and whether the user must reload before connecting. [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67)
3. The system reads the sign-in session, the ConnectorOAuthGrant, and the user account. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates a ConnectorOAuthAttempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
5. The system calculates the excess, the final sequence, and the floor value. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and ReplayRecord records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Google connector authorization is unavailable". [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- Connector provider not found is returned when the requested provider is not among the supported provider scopes. [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342)
- A valid workspace ID is required when the workspace ID is not a valid UUID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- A positive actor ID is required when the user ID is not a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- A positive membership revision is required when the membership revision is not a positive integer. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)
- Exact actor session must belong to the initial account set when more than two auth sessions exist, when any session reference is not an account session reference, when a reference's account is not in the initial set, or when the actor session is missing. [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Connector source not found". [connectors/oauth_routes.py:315-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L315-L324)
- A GitHub source configuration changed is returned when the source generation or the row's desired revision does not match the expected values. [connectors/oauth_routes.py:349-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L349-L355)
- If the condition is not met, the system shows "Connector credential ownership changed; reload before connecting". [connectors/oauth_routes.py:359-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L359-L367)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- Replay draft principal does not match admission when any principal field on the replay draft differs from the admitted value. [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- Internal checks: BR-GEN-1199, BR-GEN-1292, BR-GEN-1377, BR-GEN-1394, BR-GEN-1439, BR-GEN-1440, BR-GEN-1451, BR-GEN-1495, BR-GEN-1559, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1756, BR-GEN-1799, BR-GEN-2013, BR-GEN-2113, BR-GEN-2123, BR-GEN-2254, BR-GEN-2457, BR-GEN-2907, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3135, BR-GEN-3138, BR-GEN-3211, BR-GEN-3225, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915, BR-GEN-921 [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)

#### Postconditions

- The system creates a ConnectorOAuthAttempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
- The system may create, delete, or update the replay head and ReplayRecord records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-179: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REP-105: Rejected with "Connector credential ownership changed; reload before connecting" when the grant exists and its provider differs from the given provider, or its workspace differs from the scope workspace, or its owner differs from the owner [connectors/oauth_routes.py:359-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L359-L367)
- BR-REP-132: Rejected with "Google connector authorization is unavailable" (condition: missing client id/secret/key, bad callback scheme, path, query, fragment, credentials, origin mismatch, or non-https outside dev) [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- BR-REP-14: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
- BR-REP-194: Rejected with "Connector provider not found" when the provider is not a configured Google provider [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342) [connectors/oauth_routes.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L916-L917)
- BR-REP-206: Rejected with "A GitHub source configuration changed" [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-REP-246: Rejected with "Connector configuration changed; reload before connecting" when the source generation differs from the expected source generation or the desired revision differs from the expected revision [connectors/reddit_oauth_routes.py:453-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L453-L459) [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-REP-282: Rejected with "Connector source not found" when the source is missing, its provider is not one with defined scopes, the requested provider is given and differs from the source provider, the source status is not among the allowed statuses, the source fence is missing, or the row is missing [connectors/oauth_routes.py:315-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L315-L324)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Google connect [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Test Scenarios

- [Test Scenarios: External data source connector management](fn-tests--cap-323e93ee) [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)



### UC-REP-32: Add external data source to workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REP-32 [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Goal: Let an authenticated user start connecting an external data source to the workspace after its ownership, session, and configuration checks pass. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Actors: Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Trigger: Any authenticated user chooses "Add source" on Datasource picker [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Side effects (conditional): replay head, ReplayRecord [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Confidence: inferred [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Preconditions

- Requires account write, workspace write. [connectors/oauth_routes.py:335-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L335-L335) [connectors/oauth_routes.py:336-336](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L336-L336)

#### Main Flow

1. Any authenticated user chooses Add source on the Datasource picker. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
2. The system checks that the connector provider is found, that a session digest is present, that the GitHub source configuration has not changed, and that connector credential ownership has not changed, and asks for a reload before connecting. [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67)
3. The system reads the sign-in session, the connector OAuth grant, and the user account. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates a connector OAuth attempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
5. The system calculates the excess, final sequence, and floor values. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Google connector authorization is unavailable". [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- The system reports that the connector provider was not found when the provider is not configured for scopes. [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342)
- The system requires a valid workspace ID when the workspace ID is not a valid UUID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system requires a positive actor ID when the actor ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The system requires a positive membership revision when the revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)
- The system requires the exact actor session to belong to the initial account set when more than two sessions exist, a session reference is invalid or outside the account set, or the actor session is missing. [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Connector source not found". [connectors/oauth_routes.py:315-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L315-L324)
- The system reports that a GitHub source configuration changed when the source generation or the row revision differs from the expected values. [connectors/oauth_routes.py:349-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L349-L355)
- If the condition is not met, the system shows "Connector credential ownership changed; reload before connecting". [connectors/oauth_routes.py:359-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L359-L367)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- The system reports that the replay draft principal does not match the admission when any principal value differs. [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- Internal checks: BR-GEN-1199, BR-GEN-1292, BR-GEN-1377, BR-GEN-1394, BR-GEN-1439, BR-GEN-1440, BR-GEN-1451, BR-GEN-1495, BR-GEN-1559, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1756, BR-GEN-1799, BR-GEN-2013, BR-GEN-2113, BR-GEN-2123, BR-GEN-2254, BR-GEN-2457, BR-GEN-2907, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3135, BR-GEN-3138, BR-GEN-3211, BR-GEN-3225, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915, BR-GEN-921 [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)

#### Postconditions

- The system creates a connector OAuth attempt record. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
- The system may create, delete, or update the replay head and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-179: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REP-105: Rejected with "Connector credential ownership changed; reload before connecting" when the grant exists and its provider differs from the given provider, or its workspace differs from the scope workspace, or its owner differs from the owner [connectors/oauth_routes.py:359-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L359-L367)
- BR-REP-132: Rejected with "Google connector authorization is unavailable" (condition: missing client id/secret/key, bad callback scheme, path, query, fragment, credentials, origin mismatch, or non-https outside dev) [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- BR-REP-14: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
- BR-REP-194: Rejected with "Connector provider not found" when the provider is not a configured Google provider [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342) [connectors/oauth_routes.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L916-L917)
- BR-REP-206: Rejected with "A GitHub source configuration changed" [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-REP-246: Rejected with "Connector configuration changed; reload before connecting" when the source generation differs from the expected source generation or the desired revision differs from the expected revision [connectors/reddit_oauth_routes.py:453-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L453-L459) [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-REP-282: Rejected with "Connector source not found" when the source is missing, its provider is not one with defined scopes, the requested provider is given and differs from the source provider, the source status is not among the allowed statuses, the source fence is missing, or the row is missing [connectors/oauth_routes.py:315-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L315-L324)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Datasource picker [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Test Scenarios

- [Test Scenarios: External data source connector management](fn-tests--cap-323e93ee) [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)



### UC-REP-33: Connect Reddit

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REP-33 [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Goal: Let an authenticated user start a Reddit connection for a workspace source by creating a tracked authorization attempt after the required checks pass. [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Actors: Any authenticated user [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Trigger: Any authenticated user chooses "Connect Reddit" on Reddit connect [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Side effects (conditional): replay head, ReplayRecord [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Confidence: inferred [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

#### Preconditions

- Requires account write, workspace write. [connectors/reddit_oauth_routes.py:441-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L441-L441) [connectors/reddit_oauth_routes.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L442-L442)

#### Main Flow

1. The user chooses Connect Reddit on the Reddit connect screen to start Reddit authorization. [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
2. The system checks that a session digest is present and that the connector configuration and credential ownership have not changed, and it asks the user to reload before connecting if either has changed. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [connectors/reddit_oauth_routes.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L63-L63)
3. The system reads the user's sign-in session and user account to confirm who is starting the connection. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates a connector authorization attempt record for this Reddit connection. [connectors/reddit_oauth_routes.py:496-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L496-L496)
5. The system calculates the excess, final sequence, and floor values needed for the connection. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay position and replay record for the connection. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Reddit connector authorization is unavailable". [connectors/reddit_oauth_routes.py:130-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L130-L144)
- A valid workspace ID is required, so the request is refused when the workspace ID is not valid. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- A positive actor ID is required, so the request is refused when the actor ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- A valid workspace and membership role are required, so the request is refused when the workspace or the membership role is not valid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- A positive membership revision is required, so the request is refused when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/reddit_oauth_routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L355-L356)
- Exact actor session must belong to the initial account set, so the request is refused when the session is missing or does not match the accounts allowed. [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Reddit connector source not found". [connectors/reddit_oauth_routes.py:424-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L424-L431)
- Connector configuration changed; reload before connecting, so the user must reload because the source generation or revision no longer matches. [connectors/reddit_oauth_routes.py:453-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L453-L459)
- If the condition is not met, the system shows "Connector credential ownership changed; reload before connecting". [connectors/reddit_oauth_routes.py:461-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L461-L469)
- Actual configured flag and original access fence are required, so the request is refused when the configured flag or access fence is not valid. [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- Replay draft principal does not match admission, so the replay draft is refused when its principal differs from the admitted principal. [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- Internal checks: BR-GEN-1199, BR-GEN-1292, BR-GEN-1377, BR-GEN-1394, BR-GEN-1439, BR-GEN-1440, BR-GEN-1451, BR-GEN-1495, BR-GEN-1559, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1756, BR-GEN-1799, BR-GEN-2013, BR-GEN-2113, BR-GEN-2123, BR-GEN-2254, BR-GEN-2457, BR-GEN-2907, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3135, BR-GEN-3138, BR-GEN-3211, BR-GEN-3225, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915, BR-GEN-921 [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)

#### Postconditions

- The system creates a connector authorization attempt record for this Reddit connection. [connectors/reddit_oauth_routes.py:496-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L496-L496)
- The system may create, delete, or update the replay position and replay record for the connection. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-179: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-881: Rejected with "Workspace owner required" when the requester's role is not owner [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-914: Rejected with "Workspace owner required" when the actor's role is not owner, or the workspace owner is not the actor, or the actor's owner user is not the actor [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REP-103: Rejected with "Connector credential ownership changed; reload before connecting" [connectors/reddit_oauth_routes.py:461-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L461-L469)
- BR-REP-14: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
- BR-REP-196: Rejected with "Reddit connector authorization is unavailable" when the Reddit client identifier, client secret, or credential encryption key is missing, the callback URL scheme is not http or https, the callback URL has no host or its path is not the Reddit callback path, the callback URL contains a query, fragment, username, or password, the callback URL's scheme and host do not match the public origin, or the callback uses a non-https scheme outside development mode [connectors/reddit_oauth_routes.py:130-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L130-L144)
- BR-REP-236: Rejected with "Reddit connector source not found" when the source is missing, its provider is not reddit, its status is not one of the allowed statuses, the source fence is missing, or the row is missing [connectors/reddit_oauth_routes.py:424-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L424-L431)
- BR-REP-246: Rejected with "Connector configuration changed; reload before connecting" when the source generation differs from the expected source generation or the desired revision differs from the expected revision [connectors/reddit_oauth_routes.py:453-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L453-L459) [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Reddit connect [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

#### Test Scenarios

- [Test Scenarios: External data source connector management](fn-tests--cap-323e93ee) [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)



## Screens

| Screen | Route |
|---|---|
| Connector wizard [sources/source-wizard.tsx:373-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-wizard.tsx#L373-L407) | — |
| Reddit connect  | — |
| Builtin pick step [sources/builtin-sources.tsx:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L370-L371) | — |

## Data

- AISettingsRecord 
- Sign-in session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- Automation Trigger [automations/models.py:100-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L100-L159)
- Connector Capacity Slot [connectors/models.py:861-908](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L861-L908)
- ConnectorOAuthAttempt 
- ConnectorOAuthGrant 
- ConnectorProviderTerms 
- Connector Setup [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)
- ConnectorRestCredential 
- ConnectorSchedule 
- test source read and connector projection carry flags 
- GithubOAuthAttempt 
- GitHub Authorization Status [connectors/models.py:441-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L441-L460)
- GithubOAuthGrant 
- GitHub Authorization Operation [connectors/models.py:638-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L638-L707)
- Graph Reconciliation Item [temporal/models.py:363-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L363-L386)
- Graph Reconciliation Run [temporal/models.py:319-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L319-L359)
- ModuleLifecycleRecord 
- User account [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- replay head [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 

## Rules

The business rules of this feature are listed in [Business Rules: External data source connector management](fn-rules--cap-323e93ee) [_routes/common.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L131-L131) [automations/tools.py:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/tools.py#L83-L83).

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
