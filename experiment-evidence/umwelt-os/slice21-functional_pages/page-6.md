# Chat, Agents, and Automations

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/chat/stream.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/stream.py)
- [modules/chat/_worker/stream.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/stream.py)
- [modules/chat/grounding.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/grounding.py)
- [modules/chat/sql_guard.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/sql_guard.py)
- [modules/agents/harness.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/harness.py)
- [modules/agents/approvals.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py)
- [modules/agents/leases.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/leases.py)
- [modules/automations/scheduler.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py)
- [modules/chat/generative_ui/streaming.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/streaming.py)
</details>

# Chat, Agents, and Automations

This page covers how the chat, agent, and automation modules interact in Umwelt-OS. Chat handles conversations, saved templates, and citations to sources. Agents run tool calls with approvals, budgets, and recorded effects. Automations expose a bounded set of action types that agents and tools can invoke. Tool results such as webhook responses feed back into agent effect records.

The chat module stores its state in tables such as `chat_agent_activity_links`, which link agent runs to conversations. The agent harness writes tool-call records, and the trace and run modules read and redact those records. The model gateway enforces request limits for chat completions.

## Chat Conversations and Source Citations

`count_source_conversations` returns how many conversations in a workspace cite a given source. The count saturates at `cap` (default 1000). It matches both the `source_id` key written by the worker and the older `sourceId` key, and it also unions in conversations from `ResponseRun`. The code notes that this is a sequential scan over `chat_messages` and suggests a GIN index if it becomes slow.

Selections are validated before use. Selections over `MAX_CHAT_ATTACHMENTS_PER_MESSAGE` raise `ValidationFailedError`. Selections that include local-only documents raise `ConflictError` with `CHAT_SELECTION_LOCAL_ONLY`, because local-only documents are never sent to the cloud chat model.

Sources: [modules/chat/_public/conversations.py:582-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L582-L616)

Sources: [modules/chat/_public/conversations.py:600-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_public/conversations.py#L600-L616)

## Chat Templates

Saving a template takes a per-owner advisory transaction lock keyed on `chat.templates:{workspace_id}:{user_id}`. It then loads the owner's rows with `with_for_update()`. This prevents concurrent saves from exceeding `MAX_TEMPLATES` (30).

- Updating an existing template increments `version`.
- Creating a template checks the limit and raises `TemplateError("limit", ...)` when it is reached.
- `source_response_id` is set for templates created by model tool calls, so evidence cleanup can delete them. Owner-UI saves leave it `NULL`.

Sources: [modules/chat/templates.py:230-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates.py#L230-L262)

## Chat Agent Activity Data Model

The `chat_agent_activity_links` table is keyed by a unique `agent_run_id`. Its constraints enforce a 64-character `auth_session_hash`, cap `activities` at 64 JSONB entries, and use composite foreign keys so that workspace, owner, and conversation references stay consistent.

| Constraint | Definition |
|---|---|
| `uq_chat_agent_activity_run` | Unique on `agent_run_id` |
| `ck_chat_agent_activity_owner_auth` | `length(auth_session_hash) = 64` |
| `ck_chat_agent_activity_bound` | `jsonb_array_length(activities) <= 64` |
| `fk_..._conversation_id` | `(workspace_id, conversation_id)` cascades on delete |

Sources: [modules/chat/models.py:304-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L304-L342)

## Stale Chat Run Recovery

The chat worker looks for stale runs. Runs that need re-enqueueing are sent back to the `CHAT_QUEUE` through `process_chat_response` with the job ID `chat-response:{run_id}`. Failures are logged, and the next poll retries them. For each stale response, the worker reads the highest `StreamEvent.seq` for that response and marks the run failed using that sequence number and the stored privacy fence.

Sources: [modules/chat/worker.py:522-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/worker.py#L522-L545)

```mermaid
graph TD
    Poll[Worker poll] --> Stale{Stale run?}
    Stale -->|Yes| Enq[Re-enqueue process_chat_response]
    Stale -->|Yes| Seq[Read max StreamEvent seq]
    Seq --> Fail[Mark run failed]
```

## Agent Tool Call Recording

The agent harness creates an `AgentToolCall` for each tool invocation. Each record has a `started` status, the tool name (truncated to 160 characters), the tool version and schema fingerprint, and `input_source_fences`. When fences are present, `input_provenance_version` is set to 1. The record is committed with `commit_with_replay`.

Sources: [modules/agents/_harness/steps.py:191-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/steps.py#L191-L211)

## Trace Redaction

Trace redaction clears sensitive fields on eligible runs. `AgentApproval` rows have `arguments` set to `None` and `source_fences` set to `{}`. `AgentEffect` rows have `payload` set to `None`. The session is then flushed.

Sources: [modules/agents/_public/traces.py:208-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/traces.py#L208-L221)

## Agent Activity Publishing

`publish_agent_activity` is wrapped in `asyncio.timeout(2)`. If delivery fails, the exception is caught, a warning is logged with the run ID and exception type, and the agent continues. This is a deliberate degradation boundary.

Sources: [modules/agents/_public/budget.py:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/budget.py#L311-L322)

## Run Listing and Chat Linking

Run listing pages through `AgentRun` rows ordered by `created_at` and `id` descending. It fetches batches of up to 25 and stops after scanning 100 rows. A row with `chat_link_required` set is included only if its ID is in the live linked set. When a `conversation_id` filter is given, rows that do not require a chat link are skipped.

Sources: [modules/agents/_public/runs.py:330-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/runs.py#L330-L353)

## Automation Action Types

The automation tool schema accepts an array of 1 to 10 actions. Each action object requires `type`, rejects additional properties, and must be one of the following:

| Action type | Purpose |
|---|---|
| `run_agent` | Start an agent run |
| `create_task` | Create a task |
| `create_notification` | Create a notification |
| `generate_brief` | Generate a brief |
| `call_webhook` | Call an external webhook |

Sources: [modules/automations/tools.py:82-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/tools.py#L82-L99)

## Webhook Tool Effects

The webhook tool requires confirmation (`confirmation_required=True`), with a 30-second timeout, a 64,000-byte argument limit, an 8,192-byte result limit, and the `webhook.send` permission.

`_record_webhook_response` handles the response. A 2xx status marks the effect `succeeded` and returns `accepted: True`. Any other status is left for review, because generic receivers provide no idempotency guarantee.

Sources: [modules/tools/webhook.py:140-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L140-L177)

```mermaid
sequenceDiagram
    autonumber
    participant Agent
    participant Webhook as Webhook tool
    participant Receiver
    participant Effects as Effect store
    Agent->>Webhook: Send request (confirmed)
    Webhook->>Receiver: POST payload
    Receiver-->>Webhook: Status code
    alt 2xx response
        Webhook->>Effects: Mark succeeded
        Webhook-->>Agent: accepted true
    else Other status
        Webhook-->>Agent: Review required
    end
```

## GitHub Timeline Tool

The built-in timeline tool resolves the source through `sources_public.get_tool_source`, which applies scope and destination checks. It also confirms the source is a GitHub connector. If the source is missing or not GitHub, it records empty output fences and returns no items. Otherwise it reads events through `timeline_public.list_timeline` and records each evidence identity as an output fence at the source's current generation.

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

## Model Gateway Chat Limits

The gateway's chat method validates `max_tokens` (1 to 8192) and `temperature` (0 to 2) before building the payload. It accepts optional `before_send` and `after_send` hooks. `after_send` is idempotent and runs once the request is handed to the transport and again after each attempt, so callers can release send fences before the response returns.

Sources: [core/model_gateway/client.py:1097-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1097-L1123)

## Summary

Chat stores conversations, templates, and agent activity links with strict workspace scoping and size limits. Agents record tool calls with provenance fences, redact sensitive data in traces, and degrade safely when activity publishing fails. Automations and tools such as webhooks gate external effects behind confirmation, permissions, and outcome recording. Together these modules keep local-only data out of cloud model calls and keep effect records auditable.