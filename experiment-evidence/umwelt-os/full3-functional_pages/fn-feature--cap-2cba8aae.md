# Manage owner-scoped chat conversations

## What It Is For

This feature lets an owner hold ongoing conversations with an AI assistant in the workspace and receive streamed, grounded answers. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) Owners can start a new conversation in the current workspace, send messages, and watch the assistant's reply arrive as it is produced. [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474) From the chat screens, owners can list, open, rename, and delete their conversations. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) An owner can change a message in a conversation and receives a clear result, including when the workspace has changed since they last looked. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500) Owners can stop a response that is still being generated, which also clears the response's run and streamed output. [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) Owners can attach files to a conversation and receive a clear result for each upload. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) Templates have set limits, such as a name of 1 to 120 characters and a description of no more than 500 characters. [chat/templates.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L108-L108) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109) Every model call passes through a gateway that enforces privacy and capability policy, and each message is validated before it is sent to the model service. [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)

## Who Uses It

- browser.owner_principal

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-CON-07 | [Delete a chat template](fn-uc--UC-CON-07) | command | External client [chat/templates_routes.py:45-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L45-L55) |
| UC-CON-03 | [DELETE /api/v1/conversations/{conversation_id}/pending-template Conversation](fn-uc--UC-CON-03) | command | External client [chat/templates_routes.py:76-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L76-L88) |
| UC-CON-06 | [Delete conversation](fn-uc--UC-CON-06) | command | Any authenticated user [chat/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L457-L458) |
| UC-CON-09 | [Cancel conversation deletion](fn-uc--UC-CON-09) | command | Any authenticated user [chat/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L440-L441) |
| UC-CON-11 | [Save a template to the template library](fn-uc--UC-CON-11) | command | Any authenticated user [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| UC-CON-12 | [What's new on {topic} today? ChatTemplate](fn-uc--UC-CON-12) | command | Any authenticated user [templates/template-store.ts:115-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-store.ts#L115-L119) |
| UC-CON-04 | [Create chat conversation](fn-uc--UC-CON-04) | command | Any authenticated user [chat/api.ts:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L421-L422) |
| UC-CON-10 | Send Chat Message | command | Any authenticated user [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474) |
| UC-CON-08 | Change a chat message | command | Any authenticated user [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500) |
| UC-CON-13 | Upload chat attachment | command | Any authenticated user [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) |
| UC-CON-02 | [Cancel chat response](fn-uc--UC-CON-02) | command | Any authenticated user [chat/api.ts:531-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L531-L531) |
| UC-CON-05 | Create message | command | Any authenticated user [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555) |
| UC-CON-01 | [Apply a template](fn-uc--UC-CON-01) | command | Any authenticated user [templates/template-library.tsx:84-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L84-L91) [templates/template-library.tsx:106-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/templates/template-library.tsx#L106-L108) |
| UC-CON-14 | View/Search Conversation | query | Any authenticated user [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399) |
| UC-CON-15 | View/Search Conversation | query | Any authenticated user [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409) |
| UC-CON-16 | get chat attachment | query | Any authenticated user [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887) |

### UC-CON-10: Send Chat Message

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-10 [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
- Goal: Deliver the user's chat message to the conversation so the response can be shown to the user. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
- Actors: Any authenticated user [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
- Trigger: Any authenticated user starts "Send Chat Message" on Use chat send handle send [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
- Confidence: inferred [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)

#### Main Flow

1. The user starts the send message action from the chat send control. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
2. The system submits the message to the conversation's message endpoint. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response is a success before returning it. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Postconditions

- The system submits the message to the conversation's message endpoint. [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Use chat send handle send [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)

#### Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [chat/api.ts:473-474](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L473-L474)



### UC-CON-08: Change a chat message

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-08 [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
- Goal: Let any signed-in user change a message in a chat conversation and get a clear result, including when the workspace has changed underneath them. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
- Actors: Any authenticated user [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
- Trigger: Any authenticated user starts "Change a chat message" on Chat session [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
- Confidence: inferred [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)

#### Main Flow

1. Any authenticated user starts the change to a message from the chat session. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
2. The system sends the change request for that message in its conversation to the server. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Postconditions

- The system sends the change request for that message in its conversation to the server. [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat session [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)

#### Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [chat/api.ts:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L500-L500)



### UC-CON-13: Upload chat attachment

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-13 [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Goal: Let any authenticated user attach a file to a chat session and receive a clear result for the upload. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Actors: Any authenticated user [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Trigger: Any authenticated user starts "Upload chat attachment" on Chat session [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Confidence: inferred [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Main Flow

1. Any authenticated user starts uploading a chat attachment from the chat session. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
2. The system sends the attachment to the chat attachment upload service. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports success and, if it does not, reports the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Postconditions

- The system sends the attachment to the chat attachment upload service. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat session [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)



### UC-CON-05: Create message

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-CON-05 [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
- Goal: Send a validated message request to the model service and return the result to the authenticated user. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
- Actors: Any authenticated user [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
- Trigger: Any authenticated user starts "Create message" on Anthropic messages protocol create [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
- Confidence: inferred [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)

#### Main Flow

1. An authenticated user starts the create message action from the Anthropic messages protocol create screen. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
2. The system sends the create message request to the external model service. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)
3. The system checks that the required mode is provided and valid for the request. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
4. The system calculates the minimum rating condition for the request. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
5. The system checks a condition that the request must meet. [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
6. The system checks whether the response is valid, and an invalid response is reported as a model gateway error. [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (value error). [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- If a forced tool choice is requested without tools, the request fails with the message Forced tool choice needs tools. [model_gateway/anthropic.py:156-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L156-L157)
- If a forced tool choice is requested together with extended thinking, the request fails with the message Forced tool choice is not supported together with extended thinking. [model_gateway/anthropic.py:158-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L158-L161)
- If the model gateway response cannot be read as JSON, the request fails with the message Model gateway returned an invalid response. [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Postconditions

- The system sends the create message request to the external model service. [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)

#### Business Rules

- BR-CON-24: Rejected with "Forced tool choice needs tools" when the request body has no tools [model_gateway/anthropic.py:156-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L156-L157)
- BR-CON-34: Rejected with "Forced tool choice is not supported together with extended thinking" when extended thinking is enabled [model_gateway/anthropic.py:158-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L158-L161)
- BR-GEN-1913: Rejected when the Hardcover mode is neither catalog nor upcoming (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2704: Rejected when the response status is 400 or higher [connectors/live_map.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L370-L371) [model_gateway/anthropic.py:532-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L532-L537)
- BR-GEN-3650: Media proxy and tile retrieval, crawling agent reads for an instance, creating messages, lookups and listing models are covered by this calculation. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-OTH-191: Rejected with "Model gateway returned an invalid response" (condition: response.json() raises ValueError) [model_gateway/anthropic.py:491-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L491-L496)

#### Screens

- Anthropic messages protocol create [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)

#### Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [model_gateway/anthropic.py:553-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py#L553-L555)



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
4. The system reads User account. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system checks that the request does not break this rule: q must not be blank. [chat/routes.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L251-L252)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "q must not be blank". [chat/routes.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L251-L252)
- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- Internal checks: BR-GEN-1756, BR-GEN-2457, BR-GEN-905 [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)

#### Business Rules

- BR-CON-27: Rejected with "q must not be blank" when the search query is provided but contains only whitespace [chat/routes.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L251-L252)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the workspace context is missing [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat history [chat/chat-history.tsx:485-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-history.tsx#L485-L485)

#### Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [chat/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L398-L399)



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
3. The system reads Conversation Message, User account, Response Run. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [chat/conversation_service.py:27-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/conversation_service.py#L27-L32)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "Conversation not found". [chat/routes.py:443-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L443-L444)
- If the condition is not met, the system shows "This temporary conversation has expired". [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- If the condition is not met, the system shows "extra_instruction must not contain control characters". [chat/task_drafts.py:38-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L38-L41)
- If the condition is not met, the system shows "sections must not repeat". [chat/task_drafts.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L48-L49)
- Internal checks: BR-GEN-1756, BR-GEN-2457, BR-GEN-905 [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)

#### Business Rules

- BR-CON-03: Extra instruction must be at most 500 characters long [chat/task_drafts.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L31-L31)
- BR-CON-07: Topic watch message meta items may contain at most 50 items [chat/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L500-L500)
- BR-CON-10: Web search outcome result count has a value limit [chat/schemas.py:119-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L119-L119)
- BR-CON-11: Sections must be at most 6 characters long [chat/task_drafts.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L29-L29)
- BR-CON-12: Generate brief action sections must be at least 1 characters long [automations/schemas.py:195-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L195-L197) [chat/task_drafts.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L29-L29)
- BR-CON-15: Time must match the required format [chat/task_drafts.py:26-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L26-L26) [automations/scheduled-task-model.ts:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-task-model.ts#L158-L158)
- BR-CON-20: Rejected with "Conversation not found" when no conversation with the given identity exists in the workspace [_public/scheduled_task_threads.py:135-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/scheduled_task_threads.py#L135-L136) [chat/routes.py:443-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L443-L444)
- BR-CON-23: Rejected with "sections must not repeat" when the section list contains a repeated section [automations/schemas.py:208-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L208-L209) [chat/task_drafts.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L48-L49)
- BR-CON-37: Rejected with "extra_instruction must not contain control characters" when the extra instruction text contains control or format characters other than newline and tab [chat/task_drafts.py:38-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/task_drafts.py#L38-L41)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1144: Rejected with "Workspace not found" when the workspace context is missing [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1161: Rejected with "This temporary conversation has expired" when the conversation is temporary and either has no expiry time or its expiry time is at or before the current time [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat page [apps web src app workspace chat id page tsx:63-65]()

#### Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [chat/api.ts:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L409-L409)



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

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Chat session [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)

#### Test Scenarios

- [Test Scenarios: Manage owner-scoped chat conversations](fn-tests--cap-2cba8aae) [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)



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
- Agent Tool Invocation [agents/models.py:151-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L151-L199)
- BrowserPageEvidence 
- BrowserReadJob 
- ChatTemplate 
- Chat To-do Item [chat/models.py:357-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L357-L398)
- Conversation [chat/models.py:29-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L29-L95)
- Episodic memory [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)
- Memory Suggestion [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)
- Conversation Message [chat/models.py:98-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L98-L136)
- User account [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- replay head [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 
- Response Run [chat/models.py:139-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L139-L220)
- Response Stream Event [chat/models.py:274-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L274-L298)

## Rules

The business rules of this feature are listed in [Business Rules: Manage owner-scoped chat conversations](fn-rules--cap-2cba8aae) [chat/templates.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L111-L111) [chat/templates.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L109-L109).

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
