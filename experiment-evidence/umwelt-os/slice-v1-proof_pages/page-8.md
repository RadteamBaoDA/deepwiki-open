# Authentication and Session Management

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/recovery.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py)
- [core/auth/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py)
</details>

# Authentication and Session Management

Authentication and session management in Umwelt-OS is implemented primarily in `core/auth/routes.py`. It covers the lifecycle of owner sessions (listing, revoking one session, revoking all other sessions, and logout), the Google sign-in and account-linking callback, and workspace password enrollment. Session records are keyed by a hash of the bearer token, and the hash is the basis for binding downstream actions to a specific session.

The rest of the system depends on this layer. Agent approvals and automation decisions record the approving session hash, and OAuth flows for connectors (Reddit, GitHub) re-check account and session state before publishing tokens or revoking them. For related topics, see the connector and agent modules, which are outside the scope of this page.

## Session Model and Identifiers

Each `AuthSession` row is identified internally by `token_hash` and belongs to an `owner_id`. The API never exposes the token hash directly. Instead, it returns an opaque 16-character id derived with `_session_id(row.token_hash)`. The listing endpoint returns at most 100 sessions per call and marks the caller's own session through a comparison with `auth_session.token_hash`.

Sources: [core/auth/routes.py:1222-1269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1222-L1269)

| Field in `SessionInfo` | Source | Meaning |
|---|---|---|
| `id` | `_session_id(row.token_hash)` | Opaque public identifier |
| `createdAt` | `row.created_at` | Session creation time |
| `lastSeenAt` | `row.last_seen_at` | Last activity time |
| `expiresAt` | `row.expires_at` | Expiry time |
| `current` | `row.token_hash == auth_session.token_hash` | True for the caller's session |

Sources: [core/auth/routes.py:1222-1269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1222-L1269)

## Session Revocation

Two endpoints revoke sessions. Both require the `require_account_write` dependency, and the docstring of the bulk endpoint states that origin and CSRF checks are enforced by that dependency.

### Revoke All Other Sessions

`POST /sessions/revoke-others` deletes every `AuthSession` for the caller's `owner_id` whose `token_hash` differs from the current one. The count of deleted rows is returned as `revoked`, and an audit event `sessions_revoke_others` is recorded.

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant R as Auth Routes
    participant D as Database
    C->>+R: POST /sessions/revoke-others
    R->>+D: DELETE sessions where owner and hash differ
    D-->>-R: rowcount
    R->>D: commit
    R-->>-C: RevokeOthersResponse(revoked)
```

Sources: [core/auth/routes.py:1222-1269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1222-L1269)

### Revoke One Session

`DELETE /sessions/{session_id}` returns 204 on success. It applies these checks in order:

1. A `session_id` that is not 16 characters long returns 404 `Session not found`.
2. If the current `token_hash` starts with `session_id`, the request returns 409 `Use logout to end the current session`.
3. Otherwise, the delete is executed against the caller's account.

```mermaid
flowchart TD
    A[DELETE sessions id] --> B{Length is 16?}
    B -- No --> N1[404 Session not found]
    B -- Yes --> C{Current session?}
    C -- Yes --> N2[409 Use logout]
    C -- No --> D[Delete owner session]
    D --> E[204 No Content]
```

Sources: [core/auth/routes.py:1222-1269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1222-L1269)

## Google Sign-In and Account Linking

The Google callback branches on `purpose`. A `login` purpose calls `_google_login_branch`, and any other purpose calls `_google_link_branch`, which receives the request and transaction. If a branch returns `None`, the response is returned unchanged. Otherwise the code obtains `owner` and `reauthenticated_at`.

Before a session is published, the owner row is locked during issuance and then rechecked with `get_active_account(..., multi_workspace_enabled=...)`. If the account is no longer active, the code rolls back and redirects to `/login?google=error`.

```python
branch = (
    await _google_login_branch(session, settings, userinfo["sub"], response)
    if purpose == "login"
    else await _google_link_branch(
        request, session, settings, transaction, userinfo["sub"], email, response
    )
)
if branch is None:
    return response
owner, reauthenticated_at = branch
if (
    await get_active_account(
        session, owner.id, multi_workspace_enabled=settings.multi_workspace_enabled
    )
    is None
):
    await session.rollback()
    response.headers["location"] = "/login?google=error"
```

Sources: [core/auth/routes.py:1080-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1080-L1109)

## Workspace Password Enrollment

In `core/workspaces/routes.py`, an `IntegrityError` during the enrollment step triggers a rollback and a 401 response with the detail `Authentication or password enrollment required`. The error is raised without exposing the underlying exception (`from None`). The `new_account` flag is set when no existing auth record was found.

Sources: [core/workspaces/routes.py:487-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L487-L501)

## Session Binding for Agent Approvals

Agent tool approvals bind each pending action to the approving session. The `auth_session_hash` is stored with the action, and a mismatch on the stored identity fields (action id, owner, session hash, tool name, version, or schema fingerprint) is treated as a conflict instead of an update.

Sources: [modules/agents/approvals.py:112-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L112-L135)

The automation tests show the same binding. `decide_action` receives `session_hash="owner_sess"`, and on approval the action records `approved_session_hash == "owner_sess"`. A denial marks the run as failed and skips pending actions.

Sources: [tests/unit/modules/automations/test_engine.py:347-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_engine.py#L347-L377)

```mermaid
sequenceDiagram
    autonumber
    participant U as Owner Session
    participant A as Approval Logic
    participant DB as Action Store
    U->>+A: decide_action(session_hash, approve)
    A->>+DB: Load pending action
    alt approve is True
        A->>DB: Set status approved and approved_session_hash
        A-->>U: run queued
    else approve is False
        A->>DB: Set status denied, run failed
        A-->>U: pending actions skipped
    end
    deactivate DB
    deactivate A
```

Sources: [modules/agents/approvals.py:112-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L112-L135), [tests/unit/modules/automations/test_engine.py:347-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_engine.py#L347-L377)

## OAuth Operations Tied to Session and Owner State

The GitHub authorization route checks the source is `active`, that its generation matches the attempt, and that the configuration revision still matches. It then locks the `GithubOAuthCoordinator` row for the owner. If the coordinator is not `idle`, the request is rejected with 409, and otherwise it moves to `authorizing` and inserts a `GithubOAuthOperation` with state `in_progress`.

Sources: [modules/connectors/github/_routes/oauth.py:900-937](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L900-L937)

The Reddit token path rolls back on every failure and re-raises the original exception. Token revocation posts the refresh token to Reddit's revoke endpoint with `follow_redirects=False` and `trust_env=False`. The docstring notes that callers keep a reconciliation state when revocation fails.

Sources: [modules/connectors/reddit_oauth_routes.py:309-339](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L309-L339)

## Client-Side Logout Behavior

The end-to-end test signs in, opens the user menu, and selects "Sign out", which sends `POST /api/v1/auth/logout`. The test holds that response, dispatches a `umwelt:unauthorized` event, and then confirms the browser lands on `/login` without `reason=expired` in the URL.

Sources: [tests/e2e/auth.spec.ts:36-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/e2e/auth.spec.ts#L36-L59)

## Summary

Authentication and session management centers on `AuthSession` records keyed by token hash. Owners can list their sessions, revoke others in bulk, revoke a single session by its opaque id, or log out the current one. Google sign-in re-verifies account activity before issuing a session, and downstream features such as agent approvals and connector OAuth bind their state to the owner and session. The provided context did not include `core/auth/service.py`, `dependencies.py`, `models.py`, or the logout handler itself, so details of the dependency checks and token issuance are not covered here.