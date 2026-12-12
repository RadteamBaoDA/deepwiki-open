# Lifecycle: GitHub Sign-In Authorization

## Purpose and Scope

This page lists the states of GitHub Sign-In Authorization and the changes between them. [connectors/models.py:441-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L441-L460)

## States

### authorizing

The GitHub Sign-In Authorization moves from an idle state to an authorizing state when the sign-in callback from GitHub is received. After this change, the authorization is in the authorizing state, meaning the returned sign-in response is being handled. The available record does not describe the states that follow authorizing, so the outcome of this step remains an open item for further review. [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923)

### idle

The GitHub Sign-In Authorization can move into the idle state from any other state. [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) From idle, it moves into the authorizing state when the GitHub callback is received during sign-in. [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) From idle, it moves into the refreshing state when a source's GitHub authorization is refreshed. [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702) Idle is therefore the resting point that the authorization returns to from every other state. [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481)

### reconciliation_required

The GitHub Sign-In Authorization can move from any of its current states to reconciliation required. This change happens during the GitHub sign-in callback step. It also happens when a source's GitHub authorization is refreshed. [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444)

### refreshing

The GitHub Sign-In Authorization moves from an idle state to a refreshing state when a source's GitHub authorization is refreshed. While it is idle, no refresh is underway, and the change to refreshing marks the start of that refresh. The available records describe only this transition, so this summary covers no other states. [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702)

### revoking

The GitHub Sign-In Authorization can move into the revoking state from any other state. The available records describe only this one transition, so they do not list the other states or the steps that lead to them. [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> idle
    state "[any]" as ANY
    ANY --> idle : BR-CON2-61
    ANY --> reconciliation_required : GET /github/oauth/callback GitHub Sign-In Authorization, Refresh a source's GitHub OAuth authorization
    ANY --> revoking : BR-CON2-63
    idle --> authorizing : GET /github/oauth/callback GitHub Sign-In Authorization
    idle --> refreshing : Refresh a source's GitHub OAuth authorization
```

## Traceability

| Transition | Code |
|---|---|
| BR-CON2-61 | `any -> idle` [_worker/grants.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/grants.py#L179-L179) [_routes/peers.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L481-L481) |
| BR-CON2-62 | `any -> reconciliation_required` [_routes/common.py:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L199-L199) [_routes/peers.py:444-444](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L444-L444) |
| BR-CON2-63 | `any -> revoking` [_routes/peers.py:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L281-L281) |
| BR-CON2-64 | `idle -> authorizing` [_routes/oauth.py:923-923](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L923-L923) |
| BR-CON2-65 | `idle -> refreshing` [_routes/oauth.py:702-702](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L702-L702) |
