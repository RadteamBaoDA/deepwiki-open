# Lifecycle: Agent Action Record

## Purpose and Scope

This page lists the states of Agent Action Record and the changes between them. [agents/models.py:326-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L326-L378)

## States

- failed
- in_flight
- requires_review
- reserved (initial) [agents/models.py:326-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L326-L378) [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350)

## Changes of State

An Agent Action Record can move from any state to requires review. [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) During Delete conversation, an Agent Action Record that is in flight moves to requires review. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479) Also during Delete conversation, a reserved Agent Action Record moves to failed. [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) A reserved Agent Action Record can move to in flight. [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350)

## Rules That Depend on the State

- BR-GEN-3341: Rejected with "Effect outcome is not terminal" when the outcome state is neither succeeded, failed nor requires_review [agents/approvals.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L369-L370)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> reserved
    state "[any]" as ANY
    ANY --> requires_review : BR-OWN-141
    in_flight --> requires_review : Delete conversation
    reserved --> failed : Delete conversation
    reserved --> in_flight : BR-OWN-142
```

## Traceability

| Transition | Code |
|---|---|
| BR-OWN-141 | `any -> requires_review` [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) |
| BR-CON-39 | `in_flight -> requires_review` [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479) |
| BR-CON-40 | `reserved -> failed` [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) |
| BR-OWN-142 | `reserved -> in_flight` [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350) |
