# Lifecycle: GitHub Authorization Operation

## Purpose and Scope

This page lists the states of GitHub Authorization Operation and the changes between them. [connectors/models.py:638-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L638-L707)

## States

- acknowledged [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455)
- completed [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455)
- in_progress (initial) [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455) [connectors/models.py:638-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L638-L707)
- reconciliation_required [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455)
- review_required [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455)

## Changes of State

Any state can move to acknowledged when a reconnect GitHub reconciliation is started for a source. [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) Any state can move to completed when GitHub is disconnected from a source. [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) Any state can move to in progress when GitHub is disconnected from a source. [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) Any state can move to reconciliation required during the GitHub sign-in callback attempt or when GitHub authorization is refreshed for a source. [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) Any state can move to review required when GitHub is disconnected from a source. [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455)

## Rules That Depend on the State

- BR-REP-267: Rejected with "Another GitHub connection operation needs reconciliation" when the GitHub OAuth callback is received while the coordinator state is anything other than idle [_routes/oauth.py:918-922](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L918-L922)
- BR-REP-71: Rejected with "A GitHub connection operation needs reconciliation before disconnect" [_routes/peers.py:254-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L254-L259)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> in_progress
    state "[any]" as ANY
    ANY --> acknowledged : Reconnect GitHub reconciliation for a source
    ANY --> completed : Disconnect GitHub from a source
    ANY --> in_progress : Disconnect GitHub from a source
    ANY --> reconciliation_required : GET /github/oauth/callback GithubOAuthAttempt, Refresh GitHub authorization for a source
    ANY --> review_required : Disconnect GitHub from a source
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-334 | `any -> acknowledged` [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) |
| BR-REP-335 | `any -> completed` [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) |
| BR-REP-336 | `any -> in_progress` [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) |
| BR-REP-337 | `any -> reconciliation_required` [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) |
| BR-REP-338 | `any -> review_required` [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455) |
