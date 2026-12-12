# Content Translation

## What It Is For

Content Translation lets a workspace translate its content into a language the user chooses. [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) Translations are produced on demand as content is loaded, and the feature manages the settings that control this.

```mermaid
flowchart LR
  u1["Delete content translations and transla…"]
  a1("Timer")
  e1[("ContentTranslation , TranslationBatch")]
  u2["Translate workspace content into a chos…"]
  a2("User with workspace read access")
  e2[("ContentTranslation")]
  e3[("TranslationBatch")]
  e4[("TranslationSettingsRecord")]
  e5[("ContentTranslation , TranslationBatchIt…")]
  u3["Remove provider credential"]
  a3("User not determined")
  u4["Save translation settings"]
  a4("User with workspace write access")
  e6[("AuthSession , Owner")]
  e7[("TranslationSettingsRecord")]
  u5["update source status"]
  u6["Disconnect GitHub OAuth connection"]
  u7["Refresh GitHub OAuth authorization"]
  u8["Start GitHub authorization for a connec…"]
  u9["Acknowledge GitHub reconnect"]
  u10["Reset GitHub sync for a connector"]
  u11["Remove saved provider credential"]
  a5("Signed-in user")
  e8[("ConnectorWorldCredential")]
  u12["Save and test source fetch"]
  a1 --> u1
  u1 -->|"D"| e1
  a2 --> u2
  u2 -.->|"R"| e2
  u2 -->|"C"| e3
  u2 -.->|"R"| e4
  u2 -.->|"R"| e5
  a3 --> u3
  a4 --> u4
  u4 -->|"U"| e2
  u4 -.->|"R"| e6
  u4 -->|"U"| e7
  a4 --> u5
  a3 --> u6
  a3 --> u7
  a3 --> u8
  a3 --> u9
  a3 --> u10
  a5 --> u11
  u11 -.->|"R"| e6
  u11 -->|"U"| e8
  a5 --> u12
  u12 -.->|"R"| e6
  u12 -->|"U"| e8
```

[translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)

> 5 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- Timer
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-CONN-04 | Delete content translations and translation batches nightly | Remove stored content translations and translation batches on a nightly schedule. | nightly | below [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554) |
| UC-CONN-01 | Translate workspace content into a chosen language | The system creates Translation Batch. | User with workspace read access chooses "Translate to {language}" on Brief text translate | [Open](fn-uc--UC-CONN-01) [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |
| UC-CONN-06 | Remove provider credential | A user removes a provider credential from a connector so that the connector no longer uses it. | User (not determined) starts "Remove provider credential" on Connector editor | below [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) |
| UC-CONN-11 | Save translation settings | The system creates/updates TranslationSettingsRecord. | User with workspace write access chooses "Save translation settings" on Translation settings screen | [Open](fn-uc--UC-CONN-11) [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) |
| UC-CONN-15 | update source status | The system checks that the request does not break this rule: Source not found. | User with workspace write access starts "update source status" on Connector editor | below [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) |
| UC-CONN-03 | Disconnect GitHub OAuth connection |  | User (not determined) starts "Disconnect GitHub OAuth connection" on Connector editor | below [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898) |
| UC-CONN-05 | Refresh GitHub OAuth authorization | Renew a connector's GitHub OAuth authorization so that its GitHub access stays valid. | User (not determined) starts "Refresh GitHub OAuth authorization" on Connector editor | below [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884) |
| UC-CONN-14 | Start GitHub authorization for a connector |  | User (not determined) starts "Start GitHub authorization for a connector" on Connector editor | below [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874) |
| UC-CONN-02 | Acknowledge GitHub reconnect |  | User (not determined) starts "Acknowledge GitHub reconnect" on Connector editor | below [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916) |
| UC-CONN-07 | Reset GitHub sync for a connector |  | User (not determined) starts "Reset GitHub sync for a connector" on Connector editor | below [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861) |
| UC-CONN-12 | Remove saved provider credential | The system creates/updates ConnectorWorldCredential. | Signed-in user chooses "Remove saved provider credential" on Editor footer actions | [Open](fn-uc--UC-CONN-12) [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
| UC-CONN-13 | Save and test source fetch | The system creates/updates ConnectorWorldCredential. | Signed-in user chooses "Save and test fetch" on Configured editor | [Open](fn-uc--UC-CONN-13) [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
| UC-CONN-08 | Remove saved provider credential |  | User (not determined) chooses "Remove saved provider credential" on Editor footer actions | below [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |
| UC-CONN-09 | Save and test fetch | The system verifies response. | User (not determined) chooses "Save and test fetch" on Configured editor | below [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |
| UC-CONN-10 | Save onboarding step | The system creates/updates OnboardingStateRecord. | User with account write access submits Onboarding page | below [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) |
| UC-CONN-16 | Request content translation batch | The system creates Translation Batch. | User with workspace read access chooses "Translate" on Translate | [Open](fn-uc--UC-CONN-16) [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) |
| UC-CONN-17 | get git hub peers |  | User (not determined) starts "get git hub peers" on Connector editor | below [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893) |

### UC-CONN-04: Delete content translations and translation batches nightly

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-04 | Remove stored content translations and translation batches on a nightly schedule. | Timer | nightly | confirmed [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554) |

- Side effects: Translation Batch [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)

```mermaid
sequenceDiagram
  participant a1 as Timer
  participant s1 as System
  participant d1 as Data ContentTranslation , TranslationBa…
  a1->>s1: Delete content translations and transla…
  s1->>d1: deletes
  s1-->>a1: result
```

[translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)

#### Main Flow

1. The Timer starts the nightly job at hour 3, minute 17 each day. [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
2. The job deletes Content translation and Translation Batch records. [translations/lifecycle.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L59-L63) [translations/lifecycle.py:65-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L65-L69)

#### Postconditions

- The job deletes Content translation and Translation Batch records. [translations/lifecycle.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L59-L63) [translations/lifecycle.py:65-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L65-L69)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)



### UC-CONN-06: Remove provider credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-06 | A user removes a provider credential from a connector so that the connector no longer uses it. | User (not determined) | User (not determined) starts "Remove provider credential" on Connector editor | inferred [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Connector editor
  participant s1 as System
  participant x1 as DELETE /api/v1/connectors/$ id /credent…
  a1->>u1: Remove provider credential
  u1->>s1: Remove provider credential
  s1->>x1: DELETE /api/v1/connectors/$ id /credent…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)

#### Main Flow

1. The user, whose identity is not determined, starts removing the provider credential from the Connector editor screen. [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)
2. The system sends a delete request for the provider credential to the connector, including the expected revision. [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a delete request for the provider credential to the connector, including the expected revision. [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958)



### UC-CONN-15: update source status

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-15 | The system checks that the request does not break this rule: Source not found. | User with workspace write access | User with workspace write access starts "update source status" on Connector editor | inferred [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Connector editor
  participant s1 as System
  a1->>u1: update source status
  u1->>s1: update source status
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>s1: checks payload model fields set
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: A valid workspace and positive revision…
  end
  Note over s1: 6 more exceptions: see table
```

[sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)

#### Preconditions

- Requires workspace write. [sources/routes.py:193-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L193-L193)

#### Main Flow

1. User with workspace write access starts "update source status" on Connector editor. [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)
2. The system checks that the update request is valid. [sources/schemas.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L45-L45)
3. The system checks whether the source exists and rejects the request if it does not. [sources/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L203-L204)
4. The system checks that the change includes at least one non-null field and rejects the request otherwise. [sources/routes.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L205-L208)
5. The system checks that the request does not break this rule: Source not found. [sources/routes.py:216-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L216-L217)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E9 | Rejected with "Source not found" when the requested source is not found [sources/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L203-L204) | Source not found |  | [BR-GEN-3645](fn-rules--cap-gen) |
| E10 | Rejected with "At least one non-null field is required" when the source status update contains no fields, or any submitted field has a null value [sources/routes.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L205-L208) | At least one non-null field is required |  | [BR-CONN-38](fn-rules--cap-6ca3832b) |


#### Business Rules

[BR-CONN-05](fn-rules--cap-6ca3832b), [BR-CONN-38](fn-rules--cap-6ca3832b), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3645](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/schemas.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L45-L45) [sources/routes.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L205-L208)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534)



### UC-CONN-03: Disconnect GitHub OAuth connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-03 | Remove a user's GitHub OAuth connection from a connector so that GitHub access stops for that connector. | User (not determined) | User (not determined) starts "Disconnect GitHub OAuth connection" on Connector editor | inferred [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Connector editor
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /github/di…
  a1->>u1: Disconnect GitHub OAuth connection
  u1->>s1: Disconnect GitHub OAuth connection
  s1->>x1: POST /api/v1/connectors/$ id /github/di…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)

#### Main Flow

1. The user starts disconnecting the GitHub OAuth connection from the connector editor. [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)
2. The system sends a request to disconnect GitHub from the selected connector. [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the reply reports failure, and if it does, it reports the failure to the user instead of treating the disconnect as successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a request to disconnect GitHub from the selected connector. [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898)



### UC-CONN-05: Refresh GitHub OAuth authorization

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-05 | Renew a connector's GitHub OAuth authorization so that its GitHub access stays valid. | User (not determined) | User (not determined) starts "Refresh GitHub OAuth authorization" on Connector editor | inferred [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Connector editor
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /github/oa…
  a1->>u1: Refresh GitHub OAuth authorization
  u1->>s1: Refresh GitHub OAuth authorization
  s1->>x1: POST /api/v1/connectors/$ id /github/oa…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)

#### Main Flow

1. User (not determined) starts "refresh git hub o auth" on Connector editor. [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)
2. The system sends a refresh request for the connector's GitHub OAuth authorization. [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the refresh response reports a failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a refresh request for the connector's GitHub OAuth authorization. [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884)



### UC-CONN-14: Start GitHub authorization for a connector

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-14 | A user starts GitHub authorization for a connector so that the workspace can link its GitHub account. | User (not determined) | User (not determined) starts "Start GitHub authorization for a connector" on Connector editor | inferred [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Connector editor
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /github/oa…
  a1->>u1: Start GitHub authorization for a connec…
  u1->>s1: Start GitHub authorization for a connec…
  s1->>x1: POST /api/v1/connectors/$ id /github/oa…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)

#### Main Flow

1. A user starts GitHub authorization from the connector editor. [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)
2. The app asks the service to begin the GitHub authorization for this connector. [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)
3. If the response cannot be read, the app checks whether the workspace has changed since the request started. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The app checks whether the service reports success and, if it does not, shows the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The app asks the service to begin the GitHub authorization for this connector. [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874)



### UC-CONN-02: Acknowledge GitHub reconnect

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-02 | Record the acknowledgement that a GitHub reconnect has been requested for a connector so the reconciliation can proceed. | User (not determined) | User (not determined) starts "Acknowledge GitHub reconnect" on Connector editor | inferred [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Connector editor
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /github/re…
  a1->>u1: Acknowledge GitHub reconnect
  u1->>s1: Acknowledge GitHub reconnect
  s1->>x1: POST /api/v1/connectors/$ id /github/re…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)

#### Main Flow

1. The user starts acknowledging the GitHub reconnect from the connector editor. [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)
2. The app sends the acknowledgement request to the connector's GitHub reconcile reconnect endpoint. [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The app checks whether the response reports failure, and rejects the request if it does. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The app sends the acknowledgement request to the connector's GitHub reconcile reconnect endpoint. [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916)



### UC-CONN-07: Reset GitHub sync for a connector

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-07 | Reset the GitHub sync state of a connector so that its synchronization can start again from a clean state. | User (not determined) | User (not determined) starts "Reset GitHub sync for a connector" on Connector editor | inferred [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Connector editor
  participant s1 as System
  participant x1 as POST /api/v1/connectors/$ id /github/sy…
  a1->>u1: Reset GitHub sync for a connector
  u1->>s1: Reset GitHub sync for a connector
  s1->>x1: POST /api/v1/connectors/$ id /github/sy…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)

#### Main Flow

1. The user starts the reset of the GitHub sync from the connector editor. [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)
2. The system sends a request to reset the GitHub sync for the selected connector. [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a request to reset the GitHub sync for the selected connector. [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861)



### UC-CONN-08: Remove saved provider credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-08 | A user removes a saved provider credential from a connector so that the stored access is no longer kept. | User (not determined) | User (not determined) chooses "Remove saved provider credential" on Editor footer actions | inferred [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Editor footer actions
  participant s1 as System
  participant x1 as PUT /api/v1/connectors/$ id /credential…
  a1->>u1: Remove saved provider credential
  u1->>s1: Remove saved provider credential
  s1->>x1: PUT /api/v1/connectors/$ id /credential…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Main Flow

1. The user chooses Remove saved provider credential from the Editor footer actions. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
2. The system calls PUT /api/v1/connectors/${id}/credentials/native-rest. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. If the response is not successful, the system rejects the request and reports the failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system calls PUT /api/v1/connectors/${id}/credentials/native-rest. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)



### UC-CONN-09: Save and test fetch

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-09 | The system verifies response. | User (not determined) | User (not determined) chooses "Save and test fetch" on Configured editor | inferred [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Configured editor
  participant s1 as System
  participant x1 as PUT /api/v1/connectors/$ id /credential…
  a1->>u1: Save and test fetch
  u1->>s1: Save and test fetch
  s1->>x1: PUT /api/v1/connectors/$ id /credential…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Main Flow

1. A user chooses Save and test fetch in the configured editor. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
2. The system calls PUT /api/v1/connectors/${id}/credentials/native-rest. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system rejects the response if it does not report success, passes the failure details along, and returns the error. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system calls PUT /api/v1/connectors/${id}/credentials/native-rest. [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997)



### UC-CONN-10: Save onboarding step

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-10 | The system creates/updates OnboardingStateRecord. | User with account write access | User with account write access submits Onboarding page | inferred [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant u1 as UI Onboarding page
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data OnboardingStateRecord
  participant d3 as Data OnboardingStateRecord
  a1->>u1: Save onboarding step
  u1->>s1: Save onboarding step
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: writes
  Note over d3: status set from request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Positive actor and explicit configured…
  end
  break rejected
  s1-->>u1: Explicit boolean multi-workspace gate i…
  end
  break rejected
  s1-->>u1: Discover actor and workspace owner befo…
  end
  Note over s1: 15 more exceptions: see table
```

[settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)

#### Preconditions

- Requires account write. [settings/onboarding_routes.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L37-L37)

#### Main Flow

1. The user with account write access submits an onboarding step from the Onboarding page. [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)
2. The system checks that a session digest is present. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads Login session, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system creates or updates the onboarding state record. [settings/onboarding.py:61-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L61-L65) [settings/onboarding.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L81-L82)
5. The system moves the onboarding record to the updated current step. [settings/onboarding.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L95-L95)
6. The system calculates the completion time and configuration revision for the onboarding record. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97) [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Positive actor and explicit configured feature flag are required" when the acting user ID is not a positive integer or the multi-workspace setting is not a boolean [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229) | Positive actor and explicit configured feature flag are required |  | [BR-GEN-959](fn-rules--cap-gen) |
| E3 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E4 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E5 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E6 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E11 | Rejected with "Authentication required" when no active account is found for the session's owner [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244) | Authentication required |  | [BR-GEN-939](fn-rules--cap-gen) |
| E12 | Rejected with "Onboarding state singleton could not be initialized" when the onboarding state record for the acting user cannot be found [settings/onboarding.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L72-L73) | Onboarding state singleton could not be initialized |  | [BR-CONN-48](fn-rules--cap-6ca3832b) |
| E13 | Rejected with "Onboarding progress changed; reload before saving" when the stored configuration revision of the onboarding progress differs from the revision the update expects [settings/onboarding.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L74-L75) | Onboarding progress changed; reload before saving |  | [BR-CONN-52](fn-rules--cap-6ca3832b) |
| E14 | Rejected with "Completed onboarding cannot be reopened" when onboarding has already been completed and the requested step is anything other than complete [settings/onboarding.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L76-L77) | Completed onboarding cannot be reopened | AI and privacy  [en-us/onboarding.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/onboarding.json#L1-L1) | [BR-CONN-50](fn-rules--cap-6ca3832b) |
| E15 | Rejected with "Complete onboarding steps in order" when the requested onboarding step is more than one step ahead of the saved current step in the onboarding order [settings/onboarding.py:79-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L79-L80) | Complete onboarding steps in order | Sample data or import  [en-us/onboarding.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/onboarding.json#L1-L1) | [BR-CONN-41](fn-rules--cap-6ca3832b) |
| E16 | Rejected with "Choose sample data or personal import on its onboarding step" when the onboarding update supplies a data choice that differs from the data choice already recorded [settings/onboarding.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L83-L84) | Choose sample data or personal import on its onboarding step |  | [BR-CONN-60](fn-rules--cap-6ca3832b) |
| E17 | Rejected with "Choose sample data or personal import before indexing" when the onboarding update moves to indexing while the stored step is sample or import and no data choice is recorded [settings/onboarding.py:85-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L85-L90) | Choose sample data or personal import before indexing | Sample data or import  [en-us/onboarding.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/onboarding.json#L1-L1) | [BR-CONN-59](fn-rules--cap-6ca3832b) |
| E18 | Rejected with "Complete the earlier onboarding steps before finishing" when the onboarding update moves to complete while the stored step is not indexing or no data choice is recorded [settings/onboarding.py:91-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L91-L94) | Complete the earlier onboarding steps before finishing |  | [BR-CONN-58](fn-rules--cap-6ca3832b) |
| E19 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |


#### Postconditions

- The system creates or updates the onboarding state record. [settings/onboarding.py:61-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L61-L65) [settings/onboarding.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L81-L82)
- The system moves the onboarding record to the updated current step. [settings/onboarding.py:95-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L95-L95)

#### Business Rules

[BR-CONN-41](fn-rules--cap-6ca3832b), [BR-CONN-48](fn-rules--cap-6ca3832b), [BR-CONN-50](fn-rules--cap-6ca3832b), [BR-CONN-52](fn-rules--cap-6ca3832b), [BR-CONN-58](fn-rules--cap-6ca3832b), [BR-CONN-59](fn-rules--cap-6ca3832b), [BR-CONN-60](fn-rules--cap-6ca3832b), [BR-CONN-65](fn-rules--cap-6ca3832b), [BR-CONN-71](fn-rules--cap-6ca3832b), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4325](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-939](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-959](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [settings/onboarding.py:79-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L79-L80) [settings/onboarding.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L72-L73)

#### Test Scenarios

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27)



### UC-CONN-17: get git hub peers

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CONN-17 | not stated | User (not determined) | User (not determined) starts "get git hub peers" on Connector editor | inferred [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Connector editor
  participant s1 as System
  participant x1 as GET /api/v1/connectors/$ id /github/pee…
  a1->>u1: get git hub peers
  u1->>s1: get git hub peers
  s1->>x1: GET /api/v1/connectors/$ id /github/pee…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)

#### Main Flow

1. User (not determined) starts "get git hub peers" on Connector editor. [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)
2. The system calls GET /api/v1/connectors/${id}/github/peers. [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)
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

- [Test Scenarios: Content Translation](fn-tests--cap-6ca3832b) [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893)



## Screens

| Screen | Route |
|---|---|
| Brief text translate  | — |
| Connector editor  | — |
| Onboarding page [settings/onboarding-page.tsx:476-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-page.tsx#L476-L577) | — |
| Translate  | — |
| Translation settings screen [settings/translation-settings.tsx:18-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/translation-settings.tsx#L18-L107) | — |

### Translation settings screen

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Translation settings screen</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Only the workspace owner can change this setting.</div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Enable content translation</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Translate into</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Save translation settings</span></div></div></div>

[settings/translation-settings.tsx:18-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/translation-settings.tsx#L18-L107) [settings/translation-settings.tsx:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/translation-settings.tsx#L59-L65)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Enable content translation | checkbox | — | — |
| Translate into | select | — | — |
| Save translation settings | button (primary) | `!dirty \|\| save.isPending` | [UC-CONN-11](fn-uc--UC-CONN-11) |

### Onboarding page

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Onboarding page</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Set up your workspace</div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

[settings/onboarding-page.tsx:476-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-page.tsx#L476-L577) [settings/onboarding-page.tsx:500-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-page.tsx#L500-L502)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Retry | button | — | — |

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
  e2["ContentTranslation"] {
    UUID id
    UUID workspace_id
    int actor_user_id
    str resource_type
    UUID resource_id
    str resource_revision
    str content_hash
    str status "state"
  }
  e3["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e4["TranslationBatch"] {
    UUID id
    UUID workspace_id
    int actor_user_id
    str target_language
    int settings_revision
    datetime expires_at
    datetime created_at
  }
  e5["TranslationBatchItem"] {
    UUID batch_id
    int position
    UUID workspace_id
    str resource_type
    UUID resource_id
    str resource_revision
    UUID translation_id
    datetime created_at
  }
  e1 }o--|| e3 : "owner"
  %% {
```

[auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)

## Rules

The business rules of this feature are listed in [Business Rules: Content Translation](fn-rules--cap-6ca3832b): 61 validation, 7 state, 5 calculation, 2 integrity [translations/schemas.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L94-L94) [documents/schemas.py:601-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L601-L601).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-7 | Which business capability do the labels of cap-6ca3832b describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-CONN-04 | `expire_translations` [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554) |
| UC-CONN-01 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |
| UC-CONN-06 | `removeProviderCredential` [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) |
| UC-CONN-11 | `saveTranslationSettings` [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) |
| UC-CONN-15 | `updateSourceStatus` [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) |
| UC-CONN-03 | `disconnectGitHubOAuth` [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898) |
| UC-CONN-05 | `refreshGitHubOAuth` [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884) |
| UC-CONN-14 | `startGitHubOAuth` [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874) |
| UC-CONN-02 | `acknowledgeGitHubReconnect` [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916) |
| UC-CONN-07 | `resetGitHubSync` [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861) |
| UC-CONN-12 | `saveWorldProviderCredential` [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
| UC-CONN-13 | `saveWorldProviderCredential` [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) |
| UC-CONN-08 | `saveNativeRestCredential` [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |
| UC-CONN-09 | `saveNativeRestCredential` [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) |
| UC-CONN-10 | `saveOnboardingStep` [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) |
| UC-CONN-16 | `useStoryListPresentation.translateStory` [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) |
| UC-CONN-17 | — [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893) |
