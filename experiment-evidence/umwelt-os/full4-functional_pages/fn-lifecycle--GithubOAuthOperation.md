# Lifecycle: GithubOAuthOperation

## Purpose and Scope

This page describes the stages of the GitHub authorization process and the transitions between them. [connectors/models.py:638-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L638-L707)

## States

- acknowledged
- completed
- in_progress (initial) [connectors/models.py:638-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L638-L707)
- reconciliation_required
- review_required [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455)

## Changes of State

- When a user reconnects a GitHub source through the reconciliation flow, the GitHub OAuth operation moves from any prior state to acknowledged. [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) - When a user disconnects a GitHub source, the operation moves from any prior state to in progress. [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) - Once that disconnection completes, the operation moves from any state to completed. [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) - If the disconnection needs a manual check, the operation moves from any state to review required instead. [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455) - When the GitHub authorization return is handled, or a access grant is refreshed, the operation can move from any state to reconciliation required. [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209)

## Rules That Depend on the State

- BR-REP-295: Rejected with "Another GitHub connection operation needs reconciliation" when the GitHub OAuth coordinator state is not "idle" [_routes/oauth.py:918-922](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L918-L922)
- BR-REP-73: Rejected with "A GitHub connection operation needs reconciliation before disconnect" when the coordinator exists, its state is not idle, and the request is not an explicit revoke retry [_routes/peers.py:254-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L254-L259)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> in_progress
    state "[any]" as ANY
    ANY --> acknowledged : POST /github/oauth/callback/{source_id}/github/reconcile/reconnect GithubOAuthGrant
    ANY --> completed : Disconnect GitHub source
    ANY --> in_progress : Disconnect GitHub source
    ANY --> reconciliation_required : GET /github/oauth/callback GithubOAuthAttempt, POST /github/oauth/callback/{source_id}/github/oauth/refresh GithubOAuthGrant
    ANY --> review_required : Disconnect GitHub source
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-362 | `any -> acknowledged` [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) |
| BR-REP-363 | `any -> completed` [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) |
| BR-REP-364 | `any -> in_progress` [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) |
| BR-REP-365 | `any -> reconciliation_required` [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) |
| BR-REP-366 | `any -> review_required` [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455) |
