# Lifecycle: GitHub Authorization Operation

## Purpose and Scope

This page lists the states of GitHub Authorization Operation and the changes between them. [connectors/models.py:638-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L638-L707)

## States

- acknowledged
- completed
- in_progress (initial) [connectors/models.py:638-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L638-L707)
- reconciliation_required
- review_required [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455)

## Changes of State

Any prior state of the GitHub Authorization Operation can move to acknowledged when the GitHub reconnect reconciliation is acknowledged. [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) Any prior state can also move to in progress when GitHub is disconnected, and the GitHub Authorization Status follows the same disconnect step. [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) Any prior state can move to completed through the same disconnect step on the GitHub Authorization Status. [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) Any prior state can move to review required through that disconnect step on the GitHub Authorization Status. [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455) Any prior state can move to reconciliation required during the sign-in callback, and also during the access grant refresh. [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209)

## Rules That Depend on the State

- BR-REP-267: Rejected with "Another GitHub connection operation needs reconciliation" when the coordinator state is anything other than "idle" [_routes/oauth.py:918-922](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L918-L922)
- BR-REP-71: Rejected with "A GitHub connection operation needs reconciliation before disconnect" when an existing GitHub connection coordinator is not in the idle state and the request is not an explicit revoke retry [_routes/peers.py:254-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L254-L259)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> in_progress
    state "[any]" as ANY
    ANY --> acknowledged : Acknowledge GitHub reconnect reconciliation
    ANY --> completed : POST /{source_id}/github/disconnect GitHub Authorization Status
    ANY --> in_progress : POST /{source_id}/github/disconnect GitHub Authorization Status
    ANY --> reconciliation_required : GET /github/oauth/callback GithubOAuthAttempt, POST /github/oauth/callback/{source_id}/github/oauth/refresh GithubOAuthGrant
    ANY --> review_required : POST /{source_id}/github/disconnect GitHub Authorization Status
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-334 | `any -> acknowledged` [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) |
| BR-REP-335 | `any -> completed` [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) |
| BR-REP-336 | `any -> in_progress` [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) |
| BR-REP-337 | `any -> reconciliation_required` [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) |
| BR-REP-338 | `any -> review_required` [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455) |
