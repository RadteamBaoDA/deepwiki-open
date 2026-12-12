# Model Gateway and AI Connectors

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/model_gateway/client.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py)
- [core/model_gateway/factory.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/factory.py)
- [core/model_gateway/policy.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py)
- [core/model_gateway/anthropic.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/anthropic.py)
- [core/model_gateway/transport.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py)
- [modules/settings/openrouter_models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py)
- [modules/chat/web_search.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py)
- [modules/model_gateway/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py)
</details>

# Model Gateway and AI Connectors

The Model Gateway is the single path through which Umwelt-OS sends requests to language and embedding models. It wraps provider SDKs, applies a privacy policy before any egress, enforces per-attempt authorization, and owns retry behavior. Other modules (knowledge extraction, topic watching, settings validation, tools) call the gateway rather than providers directly.

The gateway is built per request from a configuration and an endpoint. Callers pass a role, a model mapping, and a `RequestPolicy`, and the gateway decides whether the destination is permitted. Callers that need a fresh check before each HTTP call supply a `before_send` hook. This page covers the gateway client, its use by the settings, connector, knowledge, and tool modules, and the test coverage that pins its behavior.

## Gateway Client and Request Flow

`ModelGateway` exposes role-based methods such as `chat`, `structured`, and embedding requests. Each call goes through `_request`, which checks the policy and then sends through a provider SDK client. The model-list path calls `before_send()` first, opens an HTTP client, and maps SDK failures to a gateway error with a static reason.

Sources: [core/model_gateway/client.py:996-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L996-L1012)

The model-list path does not expose upstream bodies or URLs in errors. It maps `APIStatusError`, `APITimeoutError`, and `APIConnectionError` to short reasons such as `upstream returned HTTP <code>` and `upstream timed out`, so callers can distinguish auth, timeout, and DNS/TLS failures without leaking content.

Sources: [core/model_gateway/client.py:996-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L996-L1012)

Embedding requests branch on the model ID. Non-Cohere models use the OpenAI-shaped body and may add `dimensions` from the mapping. Cohere models (IDs containing `cohere`) use the native v2 body (`texts`, `input_type`, `embedding_types`), and their `embeddings.float` reply is converted back to the OpenAI shape `{"data": [{"embedding": [...], "index": n}]}`.

Sources: [core/model_gateway/client.py:1435-1461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1435-L1461)

```mermaid
graph TD
    A["Caller module"] --> B["ModelGateway method"]
    B --> C["Policy check"]
    C -->|denied| D["PrivacyPolicyDenied"]
    C -->|allowed| E["before_send hook"]
    E --> F["Provider SDK client"]
    F --> G{"Model is Cohere"}
    G -->|yes| H["Native v2 body"]
    G -->|no| I["OpenAI body"]
    H --> J["Convert to OpenAI shape"]
    I --> K["Return response"]
    J --> K
```

Sources: [core/model_gateway/client.py:996-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L996-L1012), [core/model_gateway/client.py:1435-1461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1435-L1461)

## Privacy Policy and Destination Control

Every request carries a `RequestPolicy`. The policy lists permitted destinations and whether capabilities such as reasoning are allowed. A request is rejected with `PrivacyPolicyDenied` when the capability or destination is not permitted.

Sources: [tests/unit/core/test_model_gateway.py:249-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_model_gateway.py#L249-L281)

The test suite confirms two rules: invalid `max_tokens` or `temperature` values raise `ValueError` before any call, and a capability that the policy forbids raises `PrivacyPolicyDenied` with the message "denied by privacy policy".

Sources: [tests/unit/core/test_model_gateway.py:249-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_model_gateway.py#L249-L281)

| Check | Trigger | Result |
|---|---|---|
| Parameter validation | `max_tokens=0` or `temperature=2.5` | `ValueError` |
| Capability denied | `reasoning_allowed=False` | `PrivacyPolicyDenied` |
| Destination not permitted | Destination absent from `permitted_destinations` | Egress blocked |

Sources: [tests/unit/core/test_model_gateway.py:249-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_model_gateway.py#L249-L281)

## Settings Route Validation

The settings routes validate a draft AI provider before any discovery HTTP call. `resolve_draft_provider` returns a credential, a local flag, and a destination. If neither a credential nor a local provider exists, the route returns HTTP 409 with "Configure a gateway credential first".

Sources: [modules/settings/routes.py:249-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L249-L286)

The route releases the SQL session before the outbound request. The inner `recheck_send` function re-runs `check_ai_execution_config` with the exact session reference and expected configuration, then validates the endpoint. It rolls back the session in a `finally` block. The gateway is then constructed with a fixed concurrency value of `20`, the owner scope, and a gateway identity hash.

Sources: [modules/settings/routes.py:249-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L249-L286)

```mermaid
graph TD
    A["Draft provider request"] --> B["resolve_draft_provider"]
    B --> C{"Credential or local"}
    C -->|neither| D["HTTP 409 response"]
    C -->|present| E["Rollback SQL session"]
    E --> F["recheck_send"]
    F --> G["check_ai_execution_config"]
    G --> H["validate_endpoint"]
    H --> I["Construct ModelGateway"]
    I --> J["Discovery HTTP call"]
```

Sources: [modules/settings/routes.py:249-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L249-L286)

## Local and Router Provider Configuration

The Viz (OpenRouter) integration builds a gateway config by copying the base `AIExecutionConfig` and overriding the endpoint, key, and kind. The endpoint is resolved with `_endpoint`. If the owner's policy forbids the host, `endpoint_policy_denied` is set to `True`. The API key is used only for that call.

Sources: [modules/settings/_settings/viz.py:200-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/viz.py#L200-L234)

`viz_router_gateway_config` returns a derived config and a `ModelMapping` for the router. Remote providers are marked `destination="remote"` so the privacy policy applies. The router's cache identity combines the base gateway identity, the router selection (excluding secrets), and a fingerprint of the API key. Changing the router therefore invalidates only its own evidence, not the base AI revision.

Sources: [modules/settings/_settings/viz.py:200-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/viz.py#L200-L234)

| Field | Source | Purpose |
|---|---|---|
| `gateway_base_url` | `_endpoint(VIZ_OPENROUTER_URL, settings)` | Resolved endpoint |
| `gateway_kind` | Fixed to `"openrouter"` | Provider kind |
| `endpoint_policy_denied` | `endpoint is None` | Policy denial flag |
| `gateway_credential_configured` | `bool(api_key)` | Credential presence |

Sources: [modules/settings/_settings/viz.py:200-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/viz.py#L200-L234)

## Connector Topic Watch Budget and Model Calls

The topic watch connector uses a `_Model` wrapper around a role-bound gateway. Each wrapper holds the mapping, the `RequestPolicy`, a `_Budget`, and a `before_send` hook used to recheck authority per send.

Sources: [modules/connectors/_collection/topic_watch.py:111-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/topic_watch.py#L111-L154)

`_Budget` is a hard token cap. `affords(tokens)` returns true only when `used + tokens <= cap`. The gateway charges `usage.total_tokens` after each call, falling back to the estimate when usage is absent.

Sources: [modules/connectors/_collection/topic_watch.py:111-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/topic_watch.py#L111-L154)

`_Model.ask` performs one schema-constrained, tool-less call. It raises `TopicWatchFailure` with `model_not_permitted` when egress is denied, and with `ai_settings_changed` when the AI settings change mid-run. An unusable answer raises `ValueError`. Other gateway errors propagate as `ModelGatewayError` so the caller can degrade.

Sources: [modules/connectors/_collection/topic_watch.py:111-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/topic_watch.py#L111-L154)

```mermaid
graph TD
    A["Topic watch run"] --> B["_Model.ask"]
    B --> C{"Budget affords tokens"}
    C -->|no| D["Stop run"]
    C -->|yes| E["before_send recheck"]
    E -->|settings changed| F["ai_settings_changed"]
    E -->|ok| G["gateway.structured"]
    G -->|policy denied| H["model_not_permitted"]
    G -->|success| I["Charge total_tokens"]
    G -->|gateway error| J["ModelGatewayError to caller"]
```

Sources: [modules/connectors/_collection/topic_watch.py:111-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_collection/topic_watch.py#L111-L154)

## Knowledge Module Integration

The temporal knowledge client wraps the gateway for the Graphiti library. Its `_generate_response` method delegates to `_gateway_generate` with the messages, response model, and token limit. The client is configured with `temperature=0` and `max_tokens=4096`, and caching is disabled.

Sources: [modules/knowledge/temporal/_clients.py:206-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_clients.py#L206-L231)

The client's `_generate_response_with_retry` keeps Graphiti's prompt normalization but leaves retry ownership to `ModelGateway`. Retries are therefore not duplicated in the caller.

Sources: [modules/knowledge/temporal/_clients.py:206-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_clients.py#L206-L231)

## Webhook Effect Outcomes

Webhook tools are not model calls, but they use the same pattern of recording outcomes against a gateway-issued action. `_record_webhook_response` records a 2xx response as `succeeded`. Any other status is recorded as review-only, because generic receivers give no idempotency guarantee. The function returns a `ToolResult` with `accepted`, `status_code`, and `result_reference`.

Sources: [modules/tools/webhook.py:140-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L140-L177)

## Summary

The Model Gateway centralizes provider access for Umwelt-OS. It enforces privacy policy before egress, supports per-send authority rechecks, and maps provider failures to stable reasons. Settings routes, the Viz router, topic watch, and the temporal knowledge client all reuse these controls. Budget tracking, cache identity, and retry ownership are handled at the gateway or caller boundary as described above.