# Owner-Scoped Chat Conversations

## What It Is For

Owner-Scoped Chat Conversations gives each signed-in user a private set of chat conversations, where they can ask questions and receive streamed answers with grounded citations. The web interface shows each transcript as the answer arrives, so owners can follow the response in real time. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) Users start a new conversation from the chat send action, as long as the workspace context and the request are valid. [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) Model responses are generated through a fenced model gateway, which keeps every model call on one controlled path. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) Users can attach a file to a conversation so that it stays available within that conversation. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) Owners can also update a conversation. [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) When a conversation is no longer needed, the owner can permanently delete it, along with the linked agent, browser, and template records that depend on it. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) Users can save a chat template to the template library so it can be reused in future conversations. [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) They can also delete chat templates they no longer need. [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55)

## Who Uses It

- browser.owner_principal

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-CON-07 | [Delete a chat template](fn-uc--UC-CON-07) | command | External client [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) |
| UC-CON-03 | [DELETE /api/v1/conversations/{conversation_id}/pending-template Conversation](fn-uc--UC-CON-03) | command | External client [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88) |
| UC-CON-06 | [Delete conversation](fn-uc--UC-CON-06) | command | Any authenticated user [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |
| UC-CON-09 | [Update conversation](fn-uc--UC-CON-09) | command | Any authenticated user [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) |
| UC-CON-11 | [Save a template](fn-uc--UC-CON-11) | command | Any authenticated user [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| UC-CON-12 | [Stream today's news update on a chosen topic](fn-uc--UC-CON-12) | command | Any authenticated user [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| UC-CON-04 | [Create conversation](fn-uc--UC-CON-04) | command | Any authenticated user [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) |
| UC-CON-10 | Send chat message | command | Any authenticated user [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474) |
| UC-CON-08 | Mutate chat message in a conversation | command | Any authenticated user [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500) |
| UC-CON-13 | Upload chat attachment | command | Any authenticated user [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) |
| UC-CON-02 | [Cancel chat response](fn-uc--UC-CON-02) | command | Any authenticated user [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) |
| UC-CON-05 | Create message | command | Any authenticated user [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) |
| UC-CON-01 | [Use chat template](fn-uc--UC-CON-01) | command | Any authenticated user [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |
| UC-CON-14 | View/Search Conversation | query | Any authenticated user [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) |
| UC-CON-15 | View/Search Conversation | query | Any authenticated user [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409) |
| UC-CON-16 | get chat attachment | query | Any authenticated user [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887) |

### UC-CON-10: Send chat message

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-10 [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
- Goal: The system checks a condition that the request must meet. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
- Actors: Any authenticated user [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
- Trigger: Any authenticated user starts "Send chat message" on Use chat send handle send [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
- Confidence: inferred [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)

#### Main Flow

1. Any authenticated user starts "send message" on Use chat send handle send. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
2. The system submits the message to the conversation's message endpoint. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports a successful result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system submits the message to the conversation's message endpoint. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Use chat send handle send [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)

#### Test Scenarios

- [Test Scenarios: Owner-Scoped Chat Conversations](fn-tests--cap-2cba8aae) [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)



### UC-CON-08: Mutate chat message in a conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-08 [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
- Goal: The system checks a condition that the request must meet. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
- Actors: Any authenticated user [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
- Trigger: Any authenticated user starts "Mutate chat message in a conversation" on Chat session [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
- Confidence: inferred [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)

#### Main Flow

1. Any authenticated user starts the mutate message action from the chat session. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
2. The browser submits a mutation request for the selected message within its conversation. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports a failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The browser submits a mutation request for the selected message within its conversation. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat session [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)

#### Test Scenarios

- [Test Scenarios: Owner-Scoped Chat Conversations](fn-tests--cap-2cba8aae) [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)



### UC-CON-13: Upload chat attachment

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-13 [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Goal: A signed-in user attaches a file to a chat session so that it is available within that conversation. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Actors: Any authenticated user [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Trigger: Any authenticated user starts "Upload chat attachment" on Chat session [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Confidence: inferred [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Main Flow

1. The user starts uploading a chat attachment from the Chat session screen. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
2. The system submits the selected file to the chat attachment upload endpoint. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system submits the selected file to the chat attachment upload endpoint. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat session [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Test Scenarios

- [Test Scenarios: Owner-Scoped Chat Conversations](fn-tests--cap-2cba8aae) [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)



### UC-CON-05: Create message

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-05 [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
- Goal: Send a message creation request to the model service and return a valid reply to the authenticated user. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
- Actors: Any authenticated user [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
- Trigger: Any authenticated user starts "Create message" on Anthropic messages protocol create [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
- Confidence: inferred [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)

#### Main Flow

1. An authenticated user starts the create message action. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
2. The system sends the message creation request to the external model service. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
3. The system checks that the request mode is set to a required value before continuing. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
4. The system applies the minimum rating criterion to narrow the selection. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
5. The system checks a condition that the request must meet. [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
6. The system checks that the service reply is valid and reports that the model gateway returned an invalid response if it is not. [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (value error). [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- The request is refused with the message "Forced tool choice needs tools" when no tools are supplied. [model_gateway/anthropic.py:156-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L156-L157)
- The request is refused with the message "Forced tool choice is not supported together with extended thinking" when extended thinking is enabled. [model_gateway/anthropic.py:158-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L158-L161)
- The request fails with the message "Model gateway returned an invalid response" when the service reply cannot be read as JSON. [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Postconditions

- The system sends the message creation request to the external model service. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)

#### Business Rules

- BR-CON-24: Rejected with "Forced tool choice needs tools" when the request body contains no tools entry [model_gateway/anthropic.py:156-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L156-L157)
- BR-CON-34: Rejected with "Forced tool choice is not supported together with extended thinking" [model_gateway/anthropic.py:158-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L158-L161)
- BR-GEN-1913: Rejected when the mode is neither 'catalog' nor 'upcoming' (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2704: Rejected when the response status code is 400 or higher [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371) [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
- BR-GEN-3650: The media proxy, media tile, instance crawl, message creation, lookup and model listing have no calculation details supplied. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-OTH-191: Rejected with "Model gateway returned an invalid response" when the response body cannot be parsed as JSON [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Screens

- Anthropic messages protocol create [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)

#### Test Scenarios

- [Test Scenarios: Owner-Scoped Chat Conversations](fn-tests--cap-2cba8aae) [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)



### UC-CON-14: View/Search Conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-14 [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)
- Goal: not stated [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)
- Actors: Any authenticated user [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)
- Trigger: Any authenticated user chooses "Load more" on Chat history [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)
- Confidence: inferred [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)

#### Main Flow

1. Any authenticated user opens Chat history and chooses "Load more". [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)
2. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
3. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
4. The system reads Share document. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system checks that the request does not break this rule: q must not be blank. [chat/routes.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L251-L252)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "q must not be blank". [chat/routes.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L251-L252)
- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-CON-27: Rejected with "q must not be blank" when the search text is present but blank, in the None state [chat/routes.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L251-L252)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat history [chat/chat-history.tsx:485-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-history.tsx#L485-L485)

#### Test Scenarios

- [Test Scenarios: Owner-Scoped Chat Conversations](fn-tests--cap-2cba8aae) [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)



### UC-CON-15: View/Search Conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-15 [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)
- Goal: not stated [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)
- Actors: Any authenticated user [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)
- Trigger: Any authenticated user chooses "Load more" on Chat page [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)
- Confidence: inferred [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)

#### Main Flow

1. Any authenticated user opens Chat page and chooses "Load more". [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)
2. The system checks that the request does not break this rule: Conversation not found. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads Chat Message, Share document, response run. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [chat/conversation_service.py:27-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/conversation_service.py#L27-L32)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "Conversation not found". [chat/routes.py:443-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L443-L444)
- If the condition is not met, the system shows "This temporary conversation has expired". [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- If the condition is not met, the system shows "extra_instruction must not contain control characters". [chat/task_drafts.py:38-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L38-L41)
- If the condition is not met, the system shows "sections must not repeat". [chat/task_drafts.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L48-L49)

#### Business Rules

- BR-CON-03: Extra instruction must be at most 500 characters long [chat/task_drafts.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L31-L31)
- BR-CON-07: Topic watch message meta items may contain at most 50 items [chat/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L500-L500)
- BR-CON-10: Web search outcome result count has a value limit [chat/schemas.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L119-L119)
- BR-CON-11: Sections must be at most 6 characters long [chat/task_drafts.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L29-L29)
- BR-CON-12: Generate brief action sections must be at least 1 characters long [automations/schemas.py:195-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L195-L197) [chat/task_drafts.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L29-L29)
- BR-CON-15: Time must match the required format [chat/task_drafts.py:26-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L26-L26) [automations/scheduled-task-model.ts:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-task-model.ts#L158-L158)
- BR-CON-20: Rejected with "Conversation not found" when the conversation record is missing (state: None) [_public/scheduled_task_threads.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/scheduled_task_threads.py#L135-L136) [chat/routes.py:443-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L443-L444)
- BR-CON-23: Rejected with "sections must not repeat" when the value list contains duplicate entries [automations/schemas.py:208-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L208-L209) [chat/task_drafts.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L48-L49)
- BR-CON-37: Rejected with "extra_instruction must not contain control characters" when the value contains a control or format character other than a newline or tab [chat/task_drafts.py:38-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L38-L41)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the request context is None (state: None) [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1161: Rejected with "This temporary conversation has expired" when the conversation is ephemeral, its expiry is missing or no later than now, and its state is None or expired [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat page [apps web src app workspace chat id page tsx:63-65]()

#### Test Scenarios

- [Test Scenarios: Owner-Scoped Chat Conversations](fn-tests--cap-2cba8aae) [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)



### UC-CON-16: get chat attachment

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-16 [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
- Goal: not stated [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
- Actors: Any authenticated user [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
- Trigger: Any authenticated user starts "get chat attachment" on Chat session [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
- Confidence: inferred [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)

#### Main Flow

1. Any authenticated user starts "get chat attachment" on Chat session. [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
2. The system calls GET /api/v1/documents/chat-attachments/{documentId}. [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat session [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)

#### Test Scenarios

- [Test Scenarios: Owner-Scoped Chat Conversations](fn-tests--cap-2cba8aae) [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)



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

## Data

- Agent Activity Link [chat/models.py:301-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L301-L354)
- Agent Tool Call [agents/models.py:151-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L151-L199)
- BrowserPageEvidence 
- BrowserReadJob 
- ChatTemplate 
- Chat To-do Item [chat/models.py:357-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L357-L398)
- Conversation [chat/models.py:29-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L29-L95)
- Assistant memory [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)
- Memory Candidate [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)
- Chat Message [chat/models.py:98-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L98-L136)
- Share document [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- replay head [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 
- response run [chat/models.py:139-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L139-L220)
- Stream Event [chat/models.py:274-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L274-L298)

## Rules

The business rules of this feature are listed in [Business Rules: Owner-Scoped Chat Conversations](fn-rules--cap-2cba8aae) [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-7 | Which business capability do the labels of cap-2cba8aae describe?  | open |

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
