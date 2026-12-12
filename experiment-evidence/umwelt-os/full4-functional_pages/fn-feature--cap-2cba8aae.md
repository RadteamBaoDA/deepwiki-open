# Owner-scoped AI chat and conversation management

## What It Is For

- Owners can create a conversation and send messages in it, and the system confirms the workspace context is still current when a response arrives. [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474) - Each message is sent to the external model service, which returns either a usable response or a clear error. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)

```mermaid
flowchart LR
  u1["Delete chat template"]
  a1("Visitor")
  e1[("Owner")]
  e2[("ChatTemplate , Conversation")]
  u2["DELETE /api/v1/conversations/ conversat…"]
  u3["Delete conversation"]
  a2("User not determined")
  e3[("AgentToolCall")]
  e4[("BrowserReadJob")]
  e5[("Conversation")]
  e6[("AgentActivityLink , Owner")]
  e7[("BrowserPageEvidence , BrowserReadJob ,…")]
  u4["Cancel conversation update"]
  u5["Save a template to the template library"]
  e8[("ChatTemplate")]
  u6["Request today s news update for a chose…"]
  u7["Create conversation"]
  u8["Send chat message"]
  u9["Mutate a chat message"]
  u10["Upload chat attachment"]
  u11["Cancel chat response"]
  e9[("StreamEvent")]
  e10[("ChatTemplate , ChatTodo , ResponseRun ,…")]
  u12["Create message"]
  a1 --> u1
  u1 -.->|"R"| e1
  u1 -->|"U"| e2
  a1 --> u2
  u2 -.->|"R"| e1
  a2 --> u3
  u3 -->|"U"| e3
  u3 -.->|"R"| e4
  u3 -->|"D"| e5
  u3 -.->|"R"| e6
  u3 -->|"U"| e7
  a2 --> u4
  u4 -->|"U"| e5
  u4 -.->|"R"| e1
  a1 --> u5
  u5 -.->|"R"| e1
  u5 -->|"U"| e8
  a1 --> u6
  u6 -.->|"R"| e1
  u6 -->|"U"| e8
  a2 --> u7
  u7 -->|"C"| e5
  u7 -.->|"R"| e1
  a2 --> u8
  a2 --> u9
  a2 --> u10
  a2 --> u11
  u11 -.->|"R"| e1
  u11 -->|"C"| e9
  u11 -->|"U"| e10
  a2 --> u12
```

[chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88)

> 4 more use cases are listed in the table below.

## Who Uses It

- Signed-in user

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-CON-07 | Delete chat template | The system deletes/updates ChatTemplate, Conversation. | DELETE /api/v1/chat/templates/{template_id} | [Open](fn-uc--UC-CON-07) [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) |
| UC-CON-03 | DELETE /api/v1/conversations/{Conversation}/pending-template Conversation | The state of Conversation changes. | DELETE /api/v1/conversations/{Conversation}/pending-template | [Open](fn-uc--UC-CON-03) [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88) |
| UC-CON-06 | Delete conversation | The system deletes Conversation. | User (not determined) chooses "Delete conversation" on Delete conversation dialog | [Open](fn-uc--UC-CON-06) [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |
| UC-CON-09 | Cancel conversation update | The system updates Conversation. | User (not determined) chooses "Cancel" on Delete conversation dialog | [Open](fn-uc--UC-CON-09) [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) |
| UC-CON-11 | Save a template to the template library | The system creates/updates ChatTemplate. | Visitor chooses "Save as template" on Template library | [Open](fn-uc--UC-CON-11) [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| UC-CON-12 | Request today's news update for a chosen topic | The system creates/updates ChatTemplate. | Visitor chooses "What's new on {topic} today?" on Streaming bubble | [Open](fn-uc--UC-CON-12) [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| UC-CON-04 | Create conversation | The system creates Conversation. | User (not determined) starts "Create conversation" on Use chat send handle send | [Open](fn-uc--UC-CON-04) [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) |
| UC-CON-10 | Send chat message |  | User (not determined) starts "Send chat message" on Use chat send handle send | below [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474) |
| UC-CON-08 | Mutate a chat message |  | User (not determined) starts "Mutate a chat message" on Chat session | below [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500) |
| UC-CON-13 | Upload chat attachment | The system verifies response. | User (not determined) starts "Upload chat attachment" on Chat session | below [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) |
| UC-CON-02 | Cancel chat response | The system deletes/updates ChatTemplate, Chat To-Do Item, response run, Stream Event. | User (not determined) starts "Cancel chat response" on Chat session | [Open](fn-uc--UC-CON-02) [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) |
| UC-CON-05 | Create message |  | User (not determined) starts "Create message" on Anthropic messages protocol create | below [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) |
| UC-CON-01 | Use template | The system updates Conversation. | Visitor chooses "Use template" on Template library | [Open](fn-uc--UC-CON-01) [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |
| UC-CON-14 | View/Search Conversation |  | User (not determined) chooses "Load more" on Chat history | below [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) |
| UC-CON-15 | View/Search Conversation |  | User (not determined) chooses "Load more" on Chat page | below [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409) |
| UC-CON-16 | get chat attachment |  | User (not determined) starts "get chat attachment" on Chat session | below [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887) |

### UC-CON-10: Send chat message

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-10 | Deliver a user's chat message to its conversation and confirm that the workspace context is still current when the response arrives. | User (not determined) | User (not determined) starts "Send chat message" on Use chat send handle send | inferred [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Use chat send handle send
  participant s1 as System
  participant x1 as POST /api/v1/conversations/ id /messages
  a1->>u1: Send chat message
  u1->>s1: Send chat message
  s1->>x1: POST /api/v1/conversations/ id /messages
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)

#### Main Flow

1. User (not determined) starts "send message" on Use chat send handle send. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
2. The system submits the message to the target conversation. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
3. The system checks whether the workspace has changed since the request began and rejects the response if it has. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. After reading the response body, the system checks again whether the workspace has changed and rejects the response if it has. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response was successful and rejects it if it was not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system submits the message to the target conversation. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)



### UC-CON-08: Mutate a chat message

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-08 | Apply a change to a chat message in the current conversation and reject the change if the workspace has changed or the server reports a failure. | User (not determined) | User (not determined) starts "Mutate a chat message" on Chat session | inferred [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Chat session
  participant s1 as System
  participant x1 as POST /api/v1/conversations/$ conversati…
  a1->>u1: Mutate a chat message
  u1->>s1: Mutate a chat message
  s1->>x1: POST /api/v1/conversations/$ conversati…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)

#### Main Flow

1. A user (not determined) starts the mutate message action from the chat session. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
2. The system sends a mutation request for the selected message to the server. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the server response reports a failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a mutation request for the selected message to the server. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)



### UC-CON-13: Upload chat attachment

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-13 | The system verifies response. | User (not determined) | User (not determined) starts "Upload chat attachment" on Chat session | inferred [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Chat session
  participant s1 as System
  participant x1 as POST /api/v1/documents/chat-attachments
  a1->>u1: Upload chat attachment
  u1->>s1: Upload chat attachment
  s1->>x1: POST /api/v1/documents/chat-attachments
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Main Flow

1. User (not determined) starts uploading a chat attachment from the Chat session screen. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
2. The system sends the attachment to the chat attachments document endpoint. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports a failure and rejects the upload if it does. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends the attachment to the chat attachments document endpoint. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)



### UC-CON-05: Create message

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-05 | Send a validated message request to the external model service and return a usable response or a clear error. | User (not determined) | User (not determined) starts "Create message" on Anthropic messages protocol create | inferred [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Anthropic messages protocol create
  participant s1 as System
  participant x1 as POST /messages
  a1->>u1: Create message
  u1->>s1: Create message
  s1->>x1: POST /messages
  s1->>s1: checks mode
  s1->>s1: checks response status code
  s1->>s1: checks response
  s1-->>u1: result
  break value error
  s1-->>u1: value error
  end
  break rejected
  s1-->>u1: Browser download limit exceeded
  end
  break rejected
  s1-->>u1: Forced tool_choice needs tools
  end
  break rejected
  s1-->>u1: Forced tool_choice is not supported tog…
  end
  Note over s1: 1 more exceptions: see table
```

[model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)

#### Main Flow

1. A user, whose role is not determined, starts the create message action. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
2. The system sends the message creation request to the external model service. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
3. The system checks that the request does not break this rule: hardcover_mode_required. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
4. The system applies the minimum rating filter so that the rating is greater than or equal to the requested minimum. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
5. The system verifies response status code. [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
6. The system checks that the request does not break this rule: Model gateway returned an invalid response. [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the Hardcover mode is neither catalog nor upcoming (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58) | value error |  | [BR-GEN-2209](fn-rules--cap-gen) |
| E2 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E3 | Rejected with "Forced tool choice needs tools" when the message has no tools defined [model_gateway/anthropic.py:156-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L156-L157) | Forced tool choice needs tools |  | [BR-CON-24](fn-rules--cap-2cba8aae) |
| E4 | Rejected with "Forced tool choice is not supported together with extended thinking" when extended thinking is enabled together with a forced tool choice [model_gateway/anthropic.py:158-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L158-L161) | Forced tool choice is not supported together with extended thinking |  | [BR-CON-35](fn-rules--cap-2cba8aae) |
| E5 | Rejected with "Model gateway returned an invalid response" (condition: response.json() raises ValueError) [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496) | Model gateway returned an invalid response |  | [BR-OTH-261](fn-rules--cap-d0941e68) |


#### Postconditions

- The system sends the message creation request to the external model service. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)

#### Business Rules

[BR-CON-24](fn-rules--cap-2cba8aae), [BR-CON-35](fn-rules--cap-2cba8aae), [BR-GEN-2209](fn-rules--cap-gen), [BR-GEN-3300](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-4374](fn-rules--cap-gen), [BR-OTH-261](fn-rules--cap-d0941e68) [model_gateway/anthropic.py:156-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L156-L157) [model_gateway/anthropic.py:158-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L158-L161)

#### Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)



### UC-CON-14: View/Search Conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-14 | not stated | User (not determined) | User (not determined) chooses "Load more" on Chat history | inferred [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Chat history
  participant s1 as System
  participant d1 as Data Owner
  a1->>u1: Load more
  u1->>s1: View/Search Conversation
  s1->>s1: checks user id
  s1->>s1: checks workspace id, role
  s1->>d1: reads
  s1->>s1: checks q
  s1-->>u1: result
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  break rejected
  s1-->>u1: Workspace not found
  end
  Note over s1: 2 more exceptions: see table
```

[chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)

#### Main Flow

1. User (not determined) opens Chat history and chooses "Load more". [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)
2. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
3. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
4. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system checks that the request does not break this rule: q must not be blank. [chat/routes.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L251-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "q must not be blank". [chat/routes.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L251-L252) | q must not be blank |  | [BR-CON-28](fn-rules--cap-2cba8aae) |
| E6 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-CON-28](fn-rules--cap-2cba8aae), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [chat/routes.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L251-L252) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

#### Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)



### UC-CON-15: View/Search Conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-15 | not stated | User (not determined) | User (not determined) chooses "Load more" on Chat page | inferred [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Chat page
  participant s1 as System
  participant d1 as Data Message , Owner , ResponseRun
  a1->>u1: Load more
  u1->>s1: View/Search Conversation
  s1->>s1: checks
  s1->>d1: reads
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 5 more exceptions: see table
```

[chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)

#### Main Flow

1. User (not determined) opens Chat page and chooses "Load more". [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)
2. The system checks that the request does not break this rule: Conversation not found. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads Chat Message, Account owner, response run. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [chat/conversation_service.py:27-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/conversation_service.py#L27-L32)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Conversation not found". [chat/routes.py:443-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L443-L444) | Conversation not found |  | [BR-CON-20](fn-rules--cap-2cba8aae) |
| E7 | If the condition is not met, the system shows "This temporary conversation has expired". [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68) | This temporary conversation has expired |  | [BR-GEN-1282](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "extra_instruction must not contain control characters". [chat/task_drafts.py:38-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L38-L41) | extra_instruction must not contain control characters |  | [BR-CON-38](fn-rules--cap-2cba8aae) |
| E9 | If the condition is not met, the system shows "sections must not repeat". [chat/task_drafts.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L48-L49) | sections must not repeat |  | [BR-CON-23](fn-rules--cap-2cba8aae) |


#### Business Rules

[BR-CON-03](fn-rules--cap-2cba8aae), [BR-CON-07](fn-rules--cap-2cba8aae), [BR-CON-10](fn-rules--cap-2cba8aae), [BR-CON-11](fn-rules--cap-2cba8aae), [BR-CON-12](fn-rules--cap-2cba8aae), [BR-CON-15](fn-rules--cap-2cba8aae), [BR-CON-20](fn-rules--cap-2cba8aae), [BR-CON-23](fn-rules--cap-2cba8aae), [BR-CON-38](fn-rules--cap-2cba8aae), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-1282](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [chat/task_drafts.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L31-L31) [chat/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L500-L500)

#### Test Scenarios

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)



### UC-CON-16: get chat attachment

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-CON-16 | not stated | User (not determined) | User (not determined) starts "get chat attachment" on Chat session | inferred [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Chat session
  participant s1 as System
  participant x1 as GET /api/v1/documents/chat-attachments/…
  a1->>u1: get chat attachment
  u1->>s1: get chat attachment
  s1->>x1: GET /api/v1/documents/chat-attachments/…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)

#### Main Flow

1. User (not determined) starts "get chat attachment" on Chat session. [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
2. The system calls GET /api/v1/documents/chat-attachments/{documentId}. [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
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

- [Test Scenarios: Owner-scoped AI chat and conversation management](fn-tests--cap-2cba8aae) [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)



## Screens

| Screen | Route |
|---|---|
| Anthropic messages protocol create  | — |
| Chat history [chat/chat-history.tsx:485-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-history.tsx#L485-L485) | — |
| Chat page [apps web src app workspace chat id page tsx:63-65]() | — |
| Chat session  | — |
| Memory privacy settings [settings/memory-privacy.tsx:26-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L26-L89) | — |
| Template library [templates/template-library.tsx:36-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L36-L126) | — |
| Delete conversation dialog [chat/conversation-actions.tsx:72-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/conversation-actions.tsx#L72-L102) | — |
| Use chat send handle send  | — |

### Memory privacy settings

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Memory privacy settings</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Delete data</div><div style="font-size:12px;opacity:.7">Choose what the assistant remembers and how long chats are kept.</div><div style="font-size:12px;opacity:.7">Deleting permanently erases these records. This cannot be undone.</div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Store conversation history</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Let the assistant suggest memories</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Auto-accept memory suggestions</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Delete forgotten memories</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Delete rejected suggestions</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Delete conversation history</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Save memory settings</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Delete selected data</span></div></div></div>

[settings/memory-privacy.tsx:26-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L26-L89) [settings/memory-privacy.tsx:110-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L110-L116)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Store conversation history | checkbox | — | — |
| Let the assistant suggest memories | checkbox | — | — |
| Auto-accept memory suggestions | checkbox | — | — |
| Delete forgotten memories | checkbox | — | — |
| Delete rejected suggestions | checkbox | — | — |
| Delete conversation history | checkbox | — | — |
| Save memory settings | button (primary) | — | UC-MEM-16 |
| Delete selected data | button | `purgeForgotten \|\| purgeRejected \|\| purgeHistory` | [UC-MEM-10](fn-uc--UC-MEM-10) |

### Template library

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Template library</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Reuse a saved or built-in widget as a starting point.</div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Use template</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Templates</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Delete template {title}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save as template</span></div></div></div>

[templates/template-library.tsx:36-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L36-L126) [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Use template | button (primary) | — | [UC-CON-01](fn-uc--UC-CON-01) |
| Templates | button | — | — |
| Delete template {title} | button | — | — |
| Save as template | button | `not (status === 'saving' \|\| status === 'saved')` | [UC-CON-11](fn-uc--UC-CON-11) |

### Delete conversation dialog

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Delete conversation dialog</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Conversation title</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Conversation title must be at most 255 characters long</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete conversation</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span></div></div></div>

[chat/conversation-actions.tsx:72-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/conversation-actions.tsx#L72-L102) [chat/conversation-actions.tsx:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/conversation-actions.tsx#L123-L128)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Conversation title | text | BR-CON-17 | — |
| Delete conversation | button (primary) | — | [UC-CON-06](fn-uc--UC-CON-06) |
| Save | button | — | — |
| Cancel | button | — | [UC-CON-09](fn-uc--UC-CON-09) |

### Chat history

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Chat history</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Archived</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Search conversations…</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more</span></div></div></div>

[chat/chat-history.tsx:485-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-history.tsx#L485-L485) [chat/chat-history.tsx:194-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-history.tsx#L194-L209)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Search conversations… | text | — | — |
| Retry | button | — | — |
| Load more | button | `!data.loadingMore` | — |

## Data

```mermaid
erDiagram
  e1["AgentActivityLink"] {
    UUID workspace_id
    UUID id
    UUID conversation_id
    UUID agent_run_id
    int owner_id
    str auth_session_hash
    list activities
    bool ephemeral
  }
  e2["AgentToolCall"] {
    UUID id
    UUID run_id
    int ordinal
    str tool_name
    str tool_version
    str schema_fingerprint
    dictstr arguments
    str status "state"
  }
  e3["ChatTodo"] {
    UUID id
    UUID workspace_id
    int actor_user_id
    UUID conversation_id
    str title
    str description
    str emoji
    str status "state"
  }
  e4["Conversation"] {
    UUID workspace_id
    int actor_user_id
    UUID id
    str title
    str context_kind
    UUID context_resource_id
    bool pinned
    bool archived
  }
  e5["Memory"] {
    UUID workspace_id
    int actor_user_id
    UUID id
    str content
    str memory_type
    dictstr provenance
    float confidence
    str status "state"
  }
  e6["MemoryCandidate"] {
    UUID workspace_id
    int actor_user_id
    UUID id
    str content
    str memory_type
    dictstr provenance
    float confidence
    str status "state"
  }
  e7["Message"] {
    UUID id
    UUID conversation_id
    str role
    str content
    str client_request_id
    str model_identity
    list citations
    dict metadata_json
  }
  e8["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e9["ReplayHead"] {
    UUID workspace_id
    int user_id
    UUID epoch
    int sequence
    int floor_sequence
    datetime updated_at
  }
  e10["ResponseRun"] {
    UUID workspace_id
    int actor_user_id
    UUID id
    UUID conversation_id
    UUID user_message_id
    UUID assistant_message_id
    str client_request_id
    str status "state"
  }
  e11["StreamEvent"] {
    UUID id
    UUID response_id
    int seq
    str event_type
    str event_id
    dict data
    datetime created_at
  }
  e1 }o--|| e4 : "conversation"
  %% {
  e1 }o--|| e8 : "owner"
  %% {
  e3 }o--|| e4 : "conversation"
  %% {
  e7 }o--|| e4 : "conversation"
  %% {
  e10 }o--|| e4 : "conversation"
  %% {
```

[chat/models.py:301-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L301-L354) [agents/models.py:151-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L151-L199)

## Rules

The business rules of this feature are listed in [Business Rules: Owner-scoped AI chat and conversation management](fn-rules--cap-2cba8aae): 38 validation, 14 state [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-6 | Which business capability do the labels of cap-2cba8aae describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-CON-07 | `delete_chat_template` [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) |
| UC-CON-03 | `clear_pending_template` [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88) |
| UC-CON-06 | `deleteConversation` [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |
| UC-CON-09 | `patchConversation` [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) |
| UC-CON-11 | `syncOne` [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| UC-CON-12 | `syncOne` [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| UC-CON-04 | `createConversation` [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) |
| UC-CON-10 | `sendMessage` [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474) |
| UC-CON-08 | `mutateMessage` [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500) |
| UC-CON-13 | `uploadChatAttachment` [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) |
| UC-CON-02 | `cancelResponse` [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) |
| UC-CON-05 | `create_message` [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) |
| UC-CON-01 | `TemplateLibrary.apply` [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |
| UC-CON-14 | — [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) |
| UC-CON-15 | — [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409) |
| UC-CON-16 | — [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887) |
