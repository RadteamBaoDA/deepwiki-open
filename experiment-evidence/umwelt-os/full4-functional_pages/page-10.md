# Backend API and Authentication

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [apps/api/main.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py)
- [apps/api/protocol.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/protocol.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [core/workspaces/access.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py)
- [core/realtime/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py)
- [core/rate_limit.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/rate_limit.py)
</details>

# Backend API and Authentication

This page covers how the backend exposes API routes that depend on authentication, owner identity, and workspace scope, as visible in the supplied source excerpts. The excerpts show OAuth callback handling for Reddit and GitHub, credential lifecycle handling, resource authorization, and error mapping.

The supplied context does not include the API entrypoint (`apps/api/main.py`), the core auth modules (`core/auth/routes.py`, `core/auth/dependencies.py`, `core/auth/service.py`), the workspace access helpers (`core/workspaces/access.py`), the realtime routes (`core/realtime/routes.py`), or the rate limiter (`core/rate_limit.py`). The sections below therefore document only the API-facing behavior visible in the supplied files, and do not describe the internals of those modules.

## OAuth Callback Handling (Reddit)

The Reddit callback route consumes a one-use authorization callback. It accepts the request only after checking the callback URL against the registered callback, and it validates the `state` parameter before any database work.

Sources: [modules/connectors/reddit_oauth_routes.py:487-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L487-L531)

### Callback validation sequence

```mermaid
sequenceDiagram
    autonumber
    participant B as Browser
    participant R as Callback Route
    participant S as DB Session
    B->>R: GET reddit callback with state
    R->>R: Compare scheme netloc and path
    alt URL mismatch
        R-->>B: 400 callback URL mismatch
    end
    R->>R: Check state is present and at most 256 chars
    alt state invalid
        R-->>B: 400 state invalid
    end
    R->>S: Admit request and lookup attempt by state hash
    S-->>R: ConnectorOAuthAttempt
    R->>S: Commit or rollback on failure
    R-->>B: RedirectResponse
```

The route compares only scheme, netloc, and path of the callback URL, then rejects an empty or oversized state. It hashes the state with `_digest` before looking up the attempt, so the raw state value is not used as a key.

Sources: [modules/connectors/reddit_oauth_routes.py:487-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L487-L531)

### Token sealing and revocation

Tokens are encrypted with `_seal` and bound to the source, operation, generation, and configuration revision. Any exception rolls back the session and re-raises the original error. Revocation calls Reddit with redirects disabled and environment trust disabled, and a 10-second timeout.

```python
async with httpx.AsyncClient(
    timeout=httpx.Timeout(10), follow_redirects=False, trust_env=False
) as client:
```

Sources: [modules/connectors/reddit_oauth_routes.py:309-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L309-L339)

Sources: [modules/connectors/reddit_oauth_routes.py:309-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L309-L339)

## GitHub Authorization Gating

The GitHub authorization path checks the source fence and the connector revision before starting an operation. Only one connection operation per owner is allowed at a time.

```mermaid
flowchart TD
    A["Load attempt and source"] --> B{"Source active and generation match?"}
    B -- No --> C["409 source changed"]
    B -- Yes --> D{"Connector revision match?"}
    D -- No --> C
    D -- Yes --> E["Lock owner coordinator row"]
    E --> F{"Coordinator state idle?"}
    F -- No --> G["409 needs reconciliation"]
    F -- Yes --> H["Set state authorizing"]
    H --> I["Insert operation in_progress"]
```

The coordinator row is loaded with `with_for_update()`, and a missing coordinator is created in the `idle` state. Each rejection path rolls back the session before raising `HTTPException`.

Sources: [modules/connectors/github/_routes/oauth.py:900-937](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L900-L937)

## Collection Request Admission (RSS)

The RSS collection route proves admission and collector currency before making an outbound request. If the captured configuration has changed, it returns 409. It also rolls back the session before the outbound HTTP call, so no database transaction is held during the network request.

Sources: [modules/connectors/routes.py:1296-1324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1296-L1324)

| Check | Behavior when failing |
|---|---|
| Configuration revision (`multi_workspace_enabled` scope) | `HTTPException` 409, "Original RSS configuration changed" |
| Admission proof (`_prove_admission`) | Raised by helper before outbound call |
| Collector currency (`_collector_current`) | Raised by helper before outbound call |
| Outbound client timeout | 65 seconds |

Sources: [modules/connectors/routes.py:1296-1324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1296-L1324)

## Credential Lifecycle and Revocation

Source credential helpers run under locks held by the caller. `revoke_source_credentials` returns early when the source is not in scope and never locks the source or auth rows itself. Credential preparation locks `CollectorCredential` rows in `token_hash` order to avoid deadlocks, and raises `ConflictError` if the source has changed.

Sources: [modules/ingestion/_credentials.py:204-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_credentials.py#L204-L248)

The docstring states that source lifecycle callers own the ordered locks and commit. This makes the revocation helper safe to call from within a larger transaction.

Sources: [modules/ingestion/_credentials.py:204-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_credentials.py#L204-L248)

## Resource Authorization

Translation inputs use a resource authorizer that returns a `ResourceAuthorization` containing the resource revision, content hash, and visibility hash. An unreadable resource returns `None`, which the caller maps to a uniform 404, so callers cannot distinguish missing from forbidden resources.

```python
for _type in _OWNERS:
    register_resource_authorizer(_type, _adapter(_type))
```

Sources: [modules/translations/inputs.py:88-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/inputs.py#L88-L108)

Entity alias creation performs admission and the access fence before taking row locks. A redirected entity raises `RedirectedEntityConflict`, and a deleted entity raises `TerminalEntityConflict`.

Sources: [modules/knowledge/entities/_crud.py:348-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L348-L380)

## Error Mapping and Outbound Responses

| Component | Mapping |
|---|---|
| Webhook 2xx response | Outcome recorded as `succeeded`, result returned as accepted |
| Webhook non-2xx response | Review-only, because generic receivers give no idempotency guarantee |
| Model gateway SDK errors | Mapped to a static reason (HTTP status, timeout, or connection), with no upstream body or URL |

Sources: [modules/tools/webhook.py:140-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L140-L177)

Sources: [core/model_gateway/client.py:996-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L996-L1012)

## Summary

The supplied files show a consistent pattern for API-facing authentication work: validate inputs before database work, hash OAuth state, lock rows in a fixed order, verify source and connector revisions before acting, roll back on failure, and return uniform or static error messages. The core auth, dependency, rate-limit, and realtime modules were not included in the context, so their implementation is not documented here.