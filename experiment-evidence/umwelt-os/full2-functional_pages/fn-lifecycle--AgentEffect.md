# Lifecycle: Agent Action Effect

## Purpose and Scope

This page lists the states of Agent Action Effect and the changes between them. [agents/models.py:326-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L326-L378)

## States

- failed [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350)
- in_flight [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350)
- requires_review [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350)
- reserved (initial) [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479) [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350) [agents/models.py:326-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L326-L378)

## Changes of State

Agent Action Effect can move from any state to requires review. [agents/worker.py:586-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L586-L586) When a Delete conversation action is in flight, its effect moves to requires review. [_public/lifecycle.py:110-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L110-L111) [_public/cleanup.py:478-479](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L478-L479) For a Delete conversation action, a reserved effect that fails moves to failed. [_public/lifecycle.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L112-L113) [_public/cleanup.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L480-L481) A reserved effect moves to in flight. [agents/approvals.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L350-L350)

## Rules That Depend on the State

- BR-GEN-1011: Rejected with "Approval not found" when the account session revalidation returns false for an owner (state False, role owner) [_public/approvals.py:197-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/approvals.py#L197-L200)
- BR-GEN-1617: Rejected when there is no lease (state None) [agents/worker.py:529-530](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L529-L530)
- BR-GEN-2763: Rejected when no record, run, or effect is found (state None), or the record's status is not approved (status approved) [agents/approvals.py:201-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L201-L234)
- BR-GEN-2765: Rejected when no record is found (state None) [dashboard/_common.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L102-L103) [dashboard/_common.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L124-L125)
- BR-GEN-3341: Rejected with "Effect outcome is not terminal" [agents/approvals.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L369-L370)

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
