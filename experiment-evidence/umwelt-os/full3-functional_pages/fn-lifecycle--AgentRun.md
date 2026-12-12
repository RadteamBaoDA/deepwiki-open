# Lifecycle: Agent Run

## Purpose and Scope

This page lists the states of Agent Run and the changes between them. [agents/models.py:28-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L28-L148)

## States

- cancelled
- failed
- queued (initial) [agents/models.py:28-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L28-L148)
- running
- waiting_approval [agents/worker.py:338-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L338-L338) [agents/worker.py:364-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L364-L364) [agents/worker.py:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L593-L593) [agents/worker.py:375-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L375-L375) [agents/worker.py:596-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L596-L600) [agents/worker.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L371-L371) [agents/approvals.py:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L795-L795) [agents/worker.py:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L603-L603) [agents/approvals.py:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L887-L887) [agents/worker.py:334-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L334-L334) [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) [_public/cleanup.py:723-724](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L723-L724) [_public/cleanup.py:920-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L920-L921) [agents/approvals.py:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L958-L958)

## Changes of State

- An agent run can move from any current state to cancelled. [agents/worker.py:338-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L338-L338) [agents/worker.py:364-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L364-L364) - An agent run can move from any current state to failed. [agents/worker.py:375-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L375-L375) [agents/worker.py:596-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L596-L600) - An agent run can move from any current state to waiting for approval. [agents/worker.py:334-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L334-L334) - A queued agent run can be cancelled. - A running agent run can be cancelled. - An agent run waiting for approval can be cancelled. [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) - A second record repeats that a queued agent run can be cancelled. - A second record repeats that an agent run waiting for approval can be cancelled. [_public/cleanup.py:723-724](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L723-L724) [_public/cleanup.py:920-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L920-L921) - An agent run waiting for approval can move to queued. [agents/approvals.py:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L958-L958)

## Rules That Depend on the State

- BR-GEN-2722: Rejected with "Effect response status is outside the HTTP range" when the effect response status is set and lies outside the HTTP range of 100 to 599 [agents/approvals.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L371-L372)
- BR-GEN-2761: Rejected with "Run was cancelled or reclaimed" when the agent run row is missing, its status is not running, cancellation was requested, evidence was revoked, or its claim generation differs from the context's claim generation [_harness/steps.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_harness/steps.py#L149-L156)
- BR-GEN-2804: Rejected with "Agent action is no longer current" when the run is missing, is owned by a different owner, is not running, has cancellation requested, has evidence revoked, has a different claim generation, or has a different auth session hash [agents/approvals.py:84-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L84-L93)
- BR-GEN-2805: Rejected with "Browser run claim is no longer current" when the run is missing, is not running, has cancellation requested, has evidence revoked, has a different claim generation, or has no auth session hash recorded [_public/budget.py:129-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/budget.py#L129-L137)
- BR-GEN-2810: Rejected (condition: run, approval or effect is missing, or run, approval or effect fields do not match the owner, session, status, expiry, tool definition, arguments or destination) [agents/approvals.py:316-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L316-L343)
- BR-GEN-3268: Rejected when the identity is missing or its status is not queued [agents/worker.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L698-L699)
- BR-GEN-3341: Rejected with "Effect outcome is not terminal" when the outcome state is neither succeeded, failed nor requires_review [agents/approvals.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L369-L370)
- BR-OWN-110: Rejected with "Agent run is no longer active" when the agent run is missing, the approval is missing, cancellation has been requested, evidence has been revoked, or the run is cancelled [agents/approvals.py:577-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L577-L584) [agents/approvals.py:874-881](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L874-L881)
- BR-OWN-131: Rejected with "Approval is no longer awaiting a decision" when the approval status is not "pending" or the agent run status is not "waiting_approval" [agents/approvals.py:882-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L882-L883)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> cancelled : BR-OWN-143
    ANY --> failed : BR-OWN-144
    ANY --> queued : Approve pending agent action, Deny a pending agent action approval
    ANY --> waiting_approval : BR-OWN-146
    queued --> cancelled : BR-OWN-147
    queued --> cancelled : BR-OWN-148
    running --> cancelled : BR-OWN-147
    waiting_approval --> cancelled : BR-OWN-147
    waiting_approval --> cancelled : BR-OWN-148
    waiting_approval --> queued : BR-OWN-149
```

## Traceability

| Transition | Code |
|---|---|
| BR-OWN-143 | `any -> cancelled` [agents/worker.py:338-338](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L338-L338) [agents/worker.py:364-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L364-L364) [agents/worker.py:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L593-L593) |
| BR-OWN-144 | `any -> failed` [agents/worker.py:375-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L375-L375) [agents/worker.py:596-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L596-L600) |
| BR-OWN-145 | `any -> queued` [agents/worker.py:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L371-L371) [agents/approvals.py:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L795-L795) [agents/worker.py:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L603-L603) [agents/approvals.py:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L887-L887) |
| BR-OWN-146 | `any -> waiting_approval` [agents/worker.py:334-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L334-L334) |
| BR-OWN-147 | `queued -> cancelled` [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) |
| BR-OWN-147 | `running -> cancelled` [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) |
| BR-OWN-147 | `waiting_approval -> cancelled` [agents/account_checkpoints.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/account_checkpoints.py#L65-L66) |
| BR-OWN-148 | `queued -> cancelled` [_public/cleanup.py:723-724](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L723-L724) [_public/cleanup.py:920-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L920-L921) |
| BR-OWN-148 | `waiting_approval -> cancelled` [_public/cleanup.py:723-724](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L723-L724) [_public/cleanup.py:920-921](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L920-L921) |
| BR-OWN-149 | `waiting_approval -> queued` [agents/approvals.py:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L958-L958) |
