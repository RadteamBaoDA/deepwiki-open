# Lifecycle: Agent External Action Record

## Purpose and Scope

This page lists the states of Agent External Action Record and the changes between them. [agents/models.py:326-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L326-L378)

## States

### failed

The Agent External Action Record moves from reserved to failed. This state change happens during the delete conversation step. The available record does not describe what triggered the failure, when it occurred, or what follow-up steps are required. [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481)

### in_flight

An Agent External Action Record enters the in-flight state when it moves from reserved to in-flight. [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350) A record in the in-flight state can move to requires review, as shown by the transition for deleting a conversation. The records provided do not describe what an Agent External Action Record contains or what triggers the move from reserved. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479)

### requires_review

A record can move from any state to Requires review. [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) Because the any-state transition applies generally, an in-flight record is covered by review in the same way as a record in any other state. The provided records do not describe any other states or transitions for this record. [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111)

### reserved

The Agent External Action Record moves from reserved to failed during a conversation deletion. [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) The Agent External Action Record also moves from reserved to in flight. [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350) These two state changes are the only ones described in the available records. [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> reserved
    state "[any]" as ANY
    ANY --> requires_review : BR-REP-135
    in_flight --> requires_review : Delete conversation
    reserved --> failed : Delete conversation
    reserved --> in_flight : BR-REP-136
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-135 | `any -> requires_review` [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) |
| BR-CONV-56 | `in_flight -> requires_review` [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479) |
| BR-CONV-57 | `reserved -> failed` [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) |
| BR-REP-136 | `reserved -> in_flight` [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350) |
