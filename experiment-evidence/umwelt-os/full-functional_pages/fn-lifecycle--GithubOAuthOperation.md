# Lifecycle: GitHub Authorization Operation

## Purpose and Scope

This page lists the states of GitHub Authorization Operation and the changes between them. [connectors/models.py:638-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L638-L707)

## States

### acknowledged

The GitHub Authorization Operation can move from any prior state to acknowledged during Reconnect GitHub reconciliation for a source. The available records do not list the other states or the conditions that lead to this change. The records also do not say whether acknowledged is a final state, so no further meaning is assumed here. [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507)

### completed

The GitHub Authorization Operation can move from any of its states to the completed state. The supplied records describe no other states or transition conditions for this operation, so completion is the only documented state change. For business readers, this means the operation is considered finished once it reaches completed, regardless of the state it was in before. [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497)

### in_progress

The GitHub Authorization Operation can move from any of its states into the in-progress state. Because this change is allowed from any starting state, an authorization operation can be placed in progress regardless of where it currently stands. The available records do not describe any other states or the conditions that trigger this change. [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320)

### reconciliation_required

The GitHub Authorization Operation can move from any of its current states into reconciliation required. This happens in two situations: when GitHub sign-in authorization returns through its callback step, and when a data source's GitHub authorization is refreshed. Because the move is allowed from any state, the operation does not need to be at a particular stage before it is flagged for reconciliation. The available records do not describe what reconciliation involves or how the operation leaves this state. [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209)

### review_required

The GitHub Authorization Operation can move from any of its current states into review required. Nothing in the available records limits which starting state is allowed, so this transition applies across the whole operation. The records do not describe what triggers the move, who carries out the review, or what follows it. [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> in_progress
    state "[any]" as ANY
    ANY --> acknowledged : Reconnect GitHub reconciliation for a source
    ANY --> completed : BR-CON2-67
    ANY --> in_progress : BR-CON2-68
    ANY --> reconciliation_required : GET /github/oauth/callback GitHub Sign-In Authorization, Refresh a source's GitHub OAuth authorization
    ANY --> review_required : BR-CON2-70
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-147 | `any -> acknowledged` [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) |
| BR-CON2-67 | `any -> completed` [_routes/peers.py:493-497](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L493-L497) |
| BR-CON2-68 | `any -> in_progress` [_routes/peers.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L316-L320) |
| BR-CON2-69 | `any -> reconciliation_required` [_routes/common.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L209-L209) |
| BR-CON2-70 | `any -> review_required` [_routes/peers.py:455-455](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L455-L455) |
