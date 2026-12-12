# Lifecycle: Task

## Purpose and Scope

This page lists the states of Task and the changes between them. [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## States

- inbox (initial) [tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)
- todo
- in_progress
- blocked
- done
- cancelled [tasks/types.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L4-L4)

## Changes of State

The server accepts any of the states above when the status is changed in: Mark a task with a new state, Update task. A screen may offer fewer values. Mark a task with a new state sends: done, todo.  Restrictions are listed under Rules That Depend on the State. [tasks/public.py:508-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L508-L508)

## Rules That Depend on the State

- BR-TAS-51: Rejected with "completed_at is only valid for a done task" when the completion time is included in the update as a non-empty value while the resulting status is not "done" [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629)
- BR-TAS-54: Completed at is the current UTC time when the payload status is "done" and is empty otherwise [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438)

