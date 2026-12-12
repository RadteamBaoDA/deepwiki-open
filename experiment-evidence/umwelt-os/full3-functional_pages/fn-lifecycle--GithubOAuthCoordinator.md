# Lifecycle: GitHub Authorization Status

## Purpose and Scope

This page lists the states of GitHub Authorization Status and the changes between them. [connectors/models.py:441-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L441-L460)

## States

- authorizing
- idle (initial) [connectors/models.py:441-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L441-L460)
- reconciliation_required
- refreshing
- revoking [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702)

## Changes of State

The GitHub Authorization Status can move to several states, and the records show which actions cause each change. [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) - **Disconnecting also starts revocation.** The same disconnect action moves the status from any state to revoking. [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) - **Disconnecting can require reconciliation.** The disconnect action can also move the status from any state to reconciliation required. - **Completing the sign-in callback can require reconciliation.** When the GitHub sign-in attempt returns through the callback, the status can move from any state to reconciliation required. - **Refreshing a grant can require reconciliation.** A refresh of the GitHub access grant can likewise move the status from any state to reconciliation required. [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) - **Starting a refresh begins refreshing.** When a refresh of the access grant starts from idle, the status moves from idle to refreshing. [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702)

## Rules That Depend on the State

- BR-REP-267: Rejected with "Another GitHub connection operation needs reconciliation" when the coordinator state is anything other than "idle" [_routes/oauth.py:918-922](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L918-L922)
- BR-REP-71: Rejected with "A GitHub connection operation needs reconciliation before disconnect" when an existing GitHub connection coordinator is not in the idle state and the request is not an explicit revoke retry [_routes/peers.py:254-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L254-L259)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> idle
    state "[any]" as ANY
    ANY --> idle : POST /{source_id}/github/disconnect GitHub Authorization Status
    ANY --> reconciliation_required : GET /github/oauth/callback GithubOAuthAttempt, POST /github/oauth/callback/{source_id}/github/oauth/refresh GithubOAuthGrant, POST /{source_id}/github/disconnect GitHub Authorization Status
    ANY --> revoking : POST /{source_id}/github/disconnect GitHub Authorization Status
    idle --> authorizing : GET /github/oauth/callback GithubOAuthAttempt
    idle --> refreshing : POST /github/oauth/callback/{source_id}/github/oauth/refresh GithubOAuthGrant
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-326 | `any -> idle` [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) |
| BR-REP-327 | `any -> reconciliation_required` [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) |
| BR-REP-328 | `any -> revoking` [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) |
| BR-REP-329 | `idle -> authorizing` [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) |
| BR-REP-330 | `idle -> refreshing` [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702) |
