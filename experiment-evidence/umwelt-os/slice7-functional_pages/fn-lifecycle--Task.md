# Lifecycle: Task

## Purpose and Scope

This page lists the states of Task and the changes between them. [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## States

- inbox (initial) [tasks/types.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L4-L4) [tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)
- todo [tasks/types.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L4-L4)
- in_progress [tasks/types.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L4-L4)
- blocked [tasks/types.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L4-L4)
- done [tasks/types.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L4-L4)
- cancelled [tasks/types.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L4-L4)

## Changes of State

The status of Task can be set to any of the states above in: Mark task state, Update a task from the task form. Restrictions are listed under Rules That Depend on the State. [tasks/public.py:508-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L508-L508)

## Rules That Depend on the State

- BR-TAS-51: Rejected with "completed_at is only valid for a done task" when a completion time is supplied while the resulting task state is not done; states: complete, completed, done [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629)

