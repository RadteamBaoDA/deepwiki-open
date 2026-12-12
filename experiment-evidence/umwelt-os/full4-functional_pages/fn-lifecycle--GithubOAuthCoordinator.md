# Lifecycle: GitHub Authorization Coordinator

## Purpose and Scope

This page lists the states of GitHub Authorization Coordinator and the changes between them. [connectors/models.py:441-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L441-L460)

## States

- authorizing
- idle (initial) [connectors/models.py:441-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L441-L460)
- reconciliation_required
- refreshing
- revoking [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702)

## Changes of State

- Disconnecting a GitHub source can move the coordinator from any state to idle. [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) - Disconnecting a source can also move it from any state to revoking. [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) - The sign-in callback, the token refresh, and a disconnect can each move the coordinator from any state to reconciliation required. [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) - When a sign-in attempt begins from idle, the coordinator moves to authorizing. [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) - When a token refresh runs against an existing grant from idle, the coordinator moves to refreshing. [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702) - Disconnecting a source has the broadest effect, since it can move the coordinator from any state to idle, revoking, or reconciliation required. [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) - The records do not describe transitions out of authorizing or refreshing, so the coordinator's next state after those steps is not covered here. [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702)

## Rules That Depend on the State

- BR-REP-295: Rejected with "Another GitHub connection operation needs reconciliation" when the GitHub OAuth coordinator state is not "idle" [_routes/oauth.py:918-922](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L918-L922)
- BR-REP-73: Rejected with "A GitHub connection operation needs reconciliation before disconnect" when the coordinator exists, its state is not idle, and the request is not an explicit revoke retry [_routes/peers.py:254-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L254-L259)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> idle
    state "[any]" as ANY
    ANY --> idle : Disconnect GitHub source
    ANY --> reconciliation_required : GET /github/oauth/callback GithubOAuthAttempt, POST /github/oauth/callback/{source_id}/github/oauth/refresh GithubOAuthGrant, Disconnect GitHub source
    ANY --> revoking : Disconnect GitHub source
    idle --> authorizing : GET /github/oauth/callback GithubOAuthAttempt
    idle --> refreshing : POST /github/oauth/callback/{source_id}/github/oauth/refresh GithubOAuthGrant
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-354 | `any -> idle` [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) |
| BR-REP-355 | `any -> reconciliation_required` [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) |
| BR-REP-356 | `any -> revoking` [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) |
| BR-REP-357 | `idle -> authorizing` [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) |
| BR-REP-358 | `idle -> refreshing` [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702) |
