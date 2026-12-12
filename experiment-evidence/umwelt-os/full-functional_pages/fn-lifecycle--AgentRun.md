# Lifecycle: AgentRun

## Purpose and Scope

This page lists the states of an agent run and the transitions between them. [agents/models.py:28-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L28-L148)

## States

### cancelled

An agent run can be cancelled from any state. [agents/worker.py:338-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L338-L338) [agents/worker.py:364-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L364-L364) A queued agent run moves to cancelled. A running agent run moves to cancelled. An agent run waiting for approval moves to cancelled. [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) The records also repeat the queued and waiting-for-approval cancellation transitions. [_public/cleanup.py:723-724](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L723-L724) [_public/cleanup.py:920-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L920-L921)

### failed

An agent run can move from any of its states to the failed state. This means a run does not need to pass through a particular sequence before it is marked as failed. The only record available describes this transition, so no other states or conditions for the failed state are covered here. [agents/worker.py:375-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L375-L375) [agents/worker.py:596-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L596-L600)

### queued

The records also link this transition to denying an agent action approval. [agents/worker.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L371-L371) [agents/approvals.py:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L795-L795) - A queued agent run can be cancelled. [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) - The records include a second entry confirming that a queued agent run can be cancelled. [_public/cleanup.py:723-724](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L723-L724) [_public/cleanup.py:920-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L920-L921) - An agent run that is waiting for approval returns to queued. [agents/approvals.py:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L958-L958)

### running

An agent run that is currently running changes its state to cancelled. The available records do not describe any other states for an agent run. [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66)

### waiting_approval

An agent run can move into the waiting-for-approval state from any other state. [agents/worker.py:334-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L334-L334) While an agent run is waiting for approval, it can be cancelled. [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) A second record repeats that a run waiting for approval moves to cancelled. [_public/cleanup.py:723-724](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L723-L724) [_public/cleanup.py:920-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L920-L921)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> cancelled : BR-REP-137
    ANY --> failed : BR-REP-138
    ANY --> queued : POST /api/v1/approvals/{approval_id}/approve Agent Tool Invocation, Deny an agent action approval
    ANY --> waiting_approval : BR-REP-140
    queued --> cancelled : BR-REP-141
    queued --> cancelled : BR-REP-142
    running --> cancelled : BR-REP-141
    waiting_approval --> cancelled : BR-REP-141
    waiting_approval --> cancelled : BR-REP-142
    waiting_approval --> queued : BR-REP-143
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-137 | `any -> cancelled` [agents/worker.py:338-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L338-L338) [agents/worker.py:364-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L364-L364) [agents/worker.py:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L593-L593) |
| BR-REP-138 | `any -> failed` [agents/worker.py:375-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L375-L375) [agents/worker.py:596-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L596-L600) |
| BR-REP-139 | `any -> queued` [agents/worker.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L371-L371) [agents/approvals.py:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L795-L795) [agents/worker.py:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L603-L603) [agents/approvals.py:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L887-L887) |
| BR-REP-140 | `any -> waiting_approval` [agents/worker.py:334-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L334-L334) |
| BR-REP-141 | `queued -> cancelled` [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) |
| BR-REP-141 | `running -> cancelled` [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) |
| BR-REP-141 | `waiting_approval -> cancelled` [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) |
| BR-REP-142 | `queued -> cancelled` [_public/cleanup.py:723-724](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L723-L724) [_public/cleanup.py:920-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L920-L921) |
| BR-REP-142 | `waiting_approval -> cancelled` [_public/cleanup.py:723-724](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L723-L724) [_public/cleanup.py:920-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L920-L921) |
| BR-REP-143 | `waiting_approval -> queued` [agents/approvals.py:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L958-L958) |
