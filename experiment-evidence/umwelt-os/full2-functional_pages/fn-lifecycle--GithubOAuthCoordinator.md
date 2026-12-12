# Lifecycle: GitHub Authorization Coordinator

## Purpose and Scope

This page lists the states of GitHub Authorization Coordinator and the changes between them. [connectors/models.py:441-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L441-L460)

## States

- authorizing [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702)
- idle (initial) [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702) [connectors/models.py:441-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L441-L460)
- reconciliation_required [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702)
- refreshing [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702)
- revoking [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702)

## Changes of State

Disconnecting GitHub from a source can also move the coordinator from any state to reconciliation required. [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) The same disconnect action moves the coordinator from any state to revoking, so access is withdrawn. [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) That return step can also move the coordinator from any state to reconciliation required. [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) Refreshing GitHub authorization for a source moves the coordinator from idle to refreshing. [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702) Refreshing authorization can also move the coordinator from any state to reconciliation required. [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444)

## Rules That Depend on the State

- BR-REP-267: Rejected with "Another GitHub connection operation needs reconciliation" when the GitHub OAuth callback is received while the coordinator state is anything other than idle [_routes/oauth.py:918-922](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L918-L922)
- BR-REP-71: Rejected with "A GitHub connection operation needs reconciliation before disconnect" [_routes/peers.py:254-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L254-L259)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> idle
    state "[any]" as ANY
    ANY --> idle : Disconnect GitHub from a source
    ANY --> reconciliation_required : GET /github/oauth/callback GithubOAuthAttempt, Refresh GitHub authorization for a source, Disconnect GitHub from a source
    ANY --> revoking : Disconnect GitHub from a source
    idle --> authorizing : GET /github/oauth/callback GithubOAuthAttempt
    idle --> refreshing : Refresh GitHub authorization for a source
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-326 | `any -> idle` [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) |
| BR-REP-327 | `any -> reconciliation_required` [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) |
| BR-REP-328 | `any -> revoking` [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) |
| BR-REP-329 | `idle -> authorizing` [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) |
| BR-REP-330 | `idle -> refreshing` [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702) |
