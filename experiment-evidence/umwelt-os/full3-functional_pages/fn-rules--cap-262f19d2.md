# Business Rules: Personal Knowledge and AI Assistant

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-AUT2-01 | Browser control event actual pages has a value limit [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) | validation | api |  |
| BR-AUT2-02 | Browser control event claim generation must be at least 1 [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44) | validation | api |  |
| BR-AUT2-03 | Todo item description must be at most 1000 characters long [chat/todos.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L51-L51) | validation | api |  |
| BR-AUT2-04 | Todo item emoji must be at most 8 characters long [chat/todos.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L52-L52) | validation | api |  |
| BR-AUT2-05 | Browser control event request ordinal has a value limit [tools/browser_control.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L46-L46) | validation | api |  |
| BR-AUT2-06 | Browser control event result hash must match the required format [tools/browser_control.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L50-L50) | validation | api |  |
| BR-AUT2-07 | Todo item title must be between 1 and 200 characters long [chat/todos.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L50-L50) | validation | api |  |
| BR-AUT2-08 | Todo item title must be between 1 and 200 characters long [chat/todos.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L50-L50) | validation | api |  |
| BR-AUT2-09 | Todo title must be at least 1 characters long [chat/todos.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L81-L81) | validation | api |  |
| BR-AUT2-10 | Todo replace todos may contain at most 50 items [chat/todos.py:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L72-L72) [todos/api.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L4-L4) | validation | api |  |
| BR-AUT2-11 | Rejected with "Browser redirect left the granted source scope" when the current target is not allowed for the payload origin and path prefix [connectors/crawl.py:545-546](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L545-L546) | validation | — |  |
| BR-AUT2-12 | Rejected with "Browser source did not return a static HTML page" when the browser source's content type, ignoring parameters and letter case, is not text/html or application/xhtml+xml [connectors/crawl.py:592-596](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L592-L596) | validation | — |  |
| BR-AUT2-13 | Rejected with "Browser service envelope exceeds its limit" [tools/browser_public.py:688-689](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L688-L689) | validation | — |  |
| BR-AUT2-14 | Rejected with "At most 50 todos are allowed" when the number of to-do items exceeds 50 [chat/todos.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L171-L172) | validation | — |  |
| BR-AUT2-15 | Rejected with "Browser service envelope exceeds its limit" when the declared content length is present, numeric, and greater than 8 * 1024 * 1024 [tools/browser_public.py:684-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L684-L685) | validation | — |  |
| BR-AUT2-16 | Rejected with "Browser network capability is unverified" [tools/browser_control.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L260-L261) [tools/browser_control.py:231-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L231-L232) | validation | — |  |
| BR-AUT2-17 | Rejected with "Browser network capability or authority is unavailable" when the browser control registration is refused [connectors/crawl.py:646-647](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L646-L647) | validation | — |  |
| BR-AUT2-18 | Rejected with "Browser service identity is invalid" when the browser service instance identity returned is not a text value, is empty, or is longer than 128 characters [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648) | validation | — |  |
| BR-AUT2-19 | Rejected with "Browser service response is invalid" when the value is not a dictionary [tools/browser_public.py:696-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L696-L697) | validation | — |  |
| BR-AUT2-20 | Rejected with "Browser redirect has no location" when no redirect location is provided by the browser source response (only when `status in {301, 302, 303, 307, 308}`) [connectors/crawl.py:586-587](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L586-L587) | validation | — |  |
| BR-AUT2-21 | Rejected with "Browser target is outside the service instance or source scope" when the service instance ID differs from the browser service instance, or the target URL, origin and path prefix are not allowed by the agent's source scope [connectors/crawl.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L642-L645) | validation | — |  |
| BR-AUT2-22 | Rejected with "Browser service instance changed" when the service instance ID differs from the browser service instance [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728) | validation | — |  |
| BR-AUT2-23 | Rejected with "Browser redirect limit exceeded" when the browser redirect count is greater than 2 (only when `status in {301, 302, 303, 307, 308}`) [connectors/crawl.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L583-L584) | validation | — |  |
| BR-AUT2-24 | Rejected with "Browser service rejected operation" when the browser service responds with an HTTP status of 400 or higher [tools/browser_public.py:691-694](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L691-L694) | validation | — |  |
| BR-AUT2-25 | Rejected with "Remote heavy guard does not exist" when no remote heavy guard exists for the given operation id [heavy_work/remote.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L119-L120) [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99) | validation | — |  |
| BR-AUT2-26 | Rejected with "Todo not found" when no chat to-do item matches the requested item within the conversation for the acting user [chat/todos.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L227-L228) | validation | — |  |
| BR-AUT2-27 | Rejected with "Remote heavy operation identity conflict" when the service instance, remote job, or nonce hash differs from the stored remote heavy operation identity [heavy_work/remote.py:83-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L83-L88) | validation | — |  |
| BR-AUT2-28 | Rejected with "Browser job was already claimed" [tools/browser_control.py:220-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L220-L230) | state | — |  |
| BR-AUT2-29 | Rejected with "Browser job authority was revoked" when the browser job authority is not valid [tools/browser_control.py:233-236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L233-L236) | state | — |  |
| BR-AUT2-30 | Rejected with "Browser request limit exceeded" when the browser request count exceeds 6 [connectors/crawl.py:543-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L543-L544) | state | — |  |
| BR-AUT2-31 | Rejected with "Browser response byte budget exceeded" when the accumulated browser response bytes exceed 5 * 1024 * 1024 [connectors/crawl.py:578-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L578-L579) | state | — |  |
| BR-AUT2-32 | Rejected with "Browser source returned an unsuccessful status" when the status is 400 or higher [connectors/crawl.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L590-L591) | state | — |  |
| BR-AUT2-33 | BrowserReadJob can change from any state to failed. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L503-L503) | state | — |  |
| BR-AUT2-34 | BrowserReadJob can change from any state to uncertain. [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774) | state | — |  |
| BR-AUT2-35 | BrowserReadJob can change from queued to running. [tools/browser_control.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L248-L248) | state | — |  |
| BR-AUT2-36 | RemoteHeavyGuard can change from any state to active. [heavy_work/remote.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L80-L80) | state | — |  |
| BR-AUT2-37 | RemoteHeavyGuard can change from active, uncertain to uncertain. [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101) | state | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-AUT2-01 | `BrowserControlEvent.actual_pages (range)` [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) |
| BR-AUT2-02 | `BrowserControlEvent.claim_generation (min)` [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44) |
| BR-AUT2-03 | `TodoItem.description (max_length)` [chat/todos.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L51-L51) |
| BR-AUT2-04 | `TodoItem.emoji (max_length)` [chat/todos.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L52-L52) |
| BR-AUT2-05 | `BrowserControlEvent.request_ordinal (range)` [tools/browser_control.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L46-L46) |
| BR-AUT2-06 | `BrowserControlEvent.result_hash (pattern)` [tools/browser_control.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L50-L50) |
| BR-AUT2-07 | `TodoItem.title (max_length)` [chat/todos.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L50-L50) |
| BR-AUT2-08 | `TodoItem.title (min_length)` [chat/todos.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L50-L50) |
| BR-AUT2-09 | `TodoPatch.title (min_length)` [chat/todos.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L81-L81) |
| BR-AUT2-10 | `TodoReplace.todos (max)`, `todos (max)` [chat/todos.py:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L72-L72) [todos/api.ts:4-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L4-L4) |
| BR-AUT2-11 | `redirect_out_of_scope` [connectors/crawl.py:545-546](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L545-L546) |
| BR-AUT2-12 | `content_type_not_html` [connectors/crawl.py:592-596](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L592-L596) |
| BR-AUT2-13 | `envelope_streamed_too_large` [tools/browser_public.py:688-689](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L688-L689) |
| BR-AUT2-14 | `replace_todos.max_todos` [chat/todos.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L171-L172) |
| BR-AUT2-15 | `envelope_declared_too_large` [tools/browser_public.py:684-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L684-L685) |
| BR-AUT2-16 | `_event_authorize:network_unverified`, `_event_register:network_unverified` [tools/browser_control.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L260-L261) [tools/browser_control.py:231-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L231-L232) |
| BR-AUT2-17 | `browser_capability_647` [connectors/crawl.py:646-647](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L646-L647) |
| BR-AUT2-18 | `service_instance_id_invalid` [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648) |
| BR-AUT2-19 | `envelope_not_object` [tools/browser_public.py:696-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L696-L697) |
| BR-AUT2-20 | `redirect_missing_location` [connectors/crawl.py:586-587](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L586-L587) |
| BR-AUT2-21 | `scope_check_645` [connectors/crawl.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L642-L645) |
| BR-AUT2-22 | `service_instance_727` [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728) |
| BR-AUT2-23 | `redirect_limit_exceeded` [connectors/crawl.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L583-L584) |
| BR-AUT2-24 | `service_http_error_status` [tools/browser_public.py:691-694](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L691-L694) |
| BR-AUT2-25 | `remote_heavy.clear.missing_guard`, `remote_heavy.mark_uncertain.missing_guard` [heavy_work/remote.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L119-L120) [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99) |
| BR-AUT2-26 | `update_todo_status.not_found` [chat/todos.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L227-L228) |
| BR-AUT2-27 | `remote_heavy.register.identity_conflict` [heavy_work/remote.py:83-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L83-L88) |
| BR-AUT2-28 | `_event_register:already_claimed` [tools/browser_control.py:220-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L220-L230) |
| BR-AUT2-29 | `_event_register:authority_revoked` [tools/browser_control.py:233-236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L233-L236) |
| BR-AUT2-30 | `request_ordinal_limit` [connectors/crawl.py:543-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L543-L544) |
| BR-AUT2-31 | `byte_budget_exceeded` [connectors/crawl.py:578-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L578-L579) |
| BR-AUT2-32 | `unsuccessful_status` [connectors/crawl.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L590-L591) |
| BR-AUT2-33 | `BrowserReadJob.status:failed`, `_fail_locked_job:failed` [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L503-L503) |
| BR-AUT2-34 | `BrowserReadJob.status:uncertain` [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774) |
| BR-AUT2-35 | `BrowserReadJob.status:queued->running` [tools/browser_control.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L248-L248) |
| BR-AUT2-36 | `remote_heavy_guard.state.initial` [heavy_work/remote.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L80-L80) |
| BR-AUT2-37 | `remote_heavy_guard.state.uncertain` [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101) |
