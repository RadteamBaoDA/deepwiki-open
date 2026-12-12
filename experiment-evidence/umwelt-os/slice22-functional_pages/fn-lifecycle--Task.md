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

The server accepts any of the states above when the status is changed in: Mark task state on task list, Update a task from the task form. A screen may offer fewer values. Mark task state on task list sends: done, todo.  Restrictions are listed under Rules That Depend on the State. [tasks/public.py:508-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L508-L508)

## Rules That Depend on the State

- BR-GOA-93: Rejected with "completed_at is only valid for a done task" (HTTP 422) when a completed at value is supplied and the resulting task status is not "done" [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629)
- BR-GOA-96: Completed at is the current UTC time when the payload status is "done", otherwise it is empty [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438)

