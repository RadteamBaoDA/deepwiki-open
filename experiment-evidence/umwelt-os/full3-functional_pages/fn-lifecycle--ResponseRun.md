# Lifecycle: Response Run

## Purpose and Scope

This page lists the states of Response Run and the changes between them. [chat/models.py:139-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L139-L220)

## States

- pending (initial) [chat/models.py:139-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L139-L220)
- streaming
- awaiting_input
- completed
- cancelled
- failed [chat/models.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L164-L164)

## Changes of State

A Response Run can move from any state back to pending. [_routes/mutation.py:251-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/mutation.py#L251-L251) Any state can move to cancelled through the Cancel chat response action. [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871) [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180) Any state can move to completed. [_worker/finalize.py:553-553](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/finalize.py#L553-L553) A pending Response Run can move to streaming. [_worker/state.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/state.py#L386-L387) A pending Response Run can move to failed. [chat/worker.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/worker.py#L442-L442) A streaming Response Run can move to awaiting input. [chat/user_input.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L215-L215) A streaming Response Run can move to failed. [_worker/settle.py:369-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L369-L369) A streaming Response Run can move back to pending. [_worker/settle.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L81-L81) A Response Run awaiting input can move to cancelled. [chat/user_input.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L277-L277) A Response Run awaiting input can move to failed. [chat/user_input.py:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L324-L324)

## Rules That Depend on the State

- BR-GEN-3305: Rejected when the run status is not "streaming" (code run_not_streaming) [chat/user_input.py:204-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L204-L205)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> cancelled : Cancel chat response
    ANY --> completed : BR-CON-43
    ANY --> pending : BR-CON-44
    awaiting_input --> cancelled : BR-CON-45
    awaiting_input --> failed : BR-CON-46
    pending --> failed : BR-CON-47
    pending --> streaming : BR-CON-48
    streaming --> awaiting_input : BR-CON-49
    streaming --> failed : BR-CON-50
    streaming --> pending : BR-CON-51
```

## Traceability

| Transition | Code |
|---|---|
| BR-CON-42 | `any -> cancelled` [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871) [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180) [_worker/settle.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L211-L211) |
| BR-CON-43 | `any -> completed` [_worker/finalize.py:553-553](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/finalize.py#L553-L553) |
| BR-CON-44 | `any -> pending` [_routes/mutation.py:251-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/mutation.py#L251-L251) |
| BR-CON-45 | `awaiting_input -> cancelled` [chat/user_input.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L277-L277) |
| BR-CON-46 | `awaiting_input -> failed` [chat/user_input.py:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L324-L324) |
| BR-CON-47 | `pending -> failed` [chat/worker.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/worker.py#L442-L442) |
| BR-CON-48 | `pending -> streaming` [_worker/state.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/state.py#L386-L387) |
| BR-CON-49 | `streaming -> awaiting_input` [chat/user_input.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L215-L215) |
| BR-CON-50 | `streaming -> failed` [_worker/settle.py:369-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L369-L369) |
| BR-CON-51 | `streaming -> pending` [_worker/settle.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L81-L81) |
