# Accuracy audit — Umwelt-OS slice wiki (functional + developer pages)

Source checked: `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c`. All `file:line` below are repository-relative at that commit.
Pages: `slice3-functional_pages/fn-*.md` (16 audited) and `slice-design_pages/` (3 audited).

## Method

- Every factual statement in running text, table rows and list items was counted (headings, "Confidence: inferred" lines, test-scenario links and Traceability tables skipped). Use-case "Summary" bullets (Goal, Actors, Trigger), preconditions, flow steps, exceptions, postconditions, rule bullets and screen bullets each count as one statement. Test-scenario rows count as two statements (scenario/expected text, coverage claim).
- Classes: **C** CORRECT, **W** WRONG (code says otherwise), **U** UNSUPPORTED (nothing in code), **V** VAGUE (true or empty, but tells a reader nothing usable: `shows ""`, `could not be worded in business terms`, `User (not determined)`, meta-text, truncated or duplicated text).
- Citations: **OK** cited range holds the evidence; **NEAR** right file, wrong lines (or cites the call site/API wrapper while the evidence is in the same file elsewhere); **WRONG** evidence is in another file, or the cited lines do not support the claim; **NONE** no citation.
- A negative claim such as "No exception found in code" / "No change to data" / "None found in code" is classed **W** when the code has the thing.

## C. Totals

### Per page

| Page | Stmts | C | W | U | V | V share | Cite OK | NEAR | WRONG | NONE |
|---|---|---|---|---|---|---|---|---|---|---|
| F: Owner task management (`fn-feature--cap-38ee0e6f`) | 36 | 24 | 4 | 0 | 8 | 22% | 22 | 4 | 8 | 2 |
| F: Strategic goal management (`fn-feature--cap-78d6abac`) | 24 | 16 | 2 | 1 | 5 | 21% | 11 | 5 | 5 | 3 |
| F: Account authentication and session management (`fn-feature--cap-fc749882`) | 26 | 16 | 6 | 0 | 4 | 15% | 19 | 3 | 2 | 2 |
| R: Owner task management (`fn-rules--cap-38ee0e6f`) | 10 | 10 | 0 | 0 | 0 | 0% | 10 | 0 | 0 | 0 |
| R: Account auth and session (`fn-rules--cap-fc749882`) | 24 | 13 | 5 | 0 | 6 | 25% | 23 | 0 | 0 | 1 |
| R: Strategic goal management | — | — | — | — | — | — | page does not exist | | | |
| UC-TAS-02 Delete task | 16 | 9 | 2 | 0 | 5 | 31% | 9 | 1 | 6 | 0 |
| UC-TAS-01 Submit task form | 14 | 5 | 4 | 0 | 5 | 36% | 7 | 1 | 6 | 0 |
| UC-TAS-03 Mark task state | 14 | 4 | 3 | 0 | 7 | 50% | 8 | 1 | 5 | 0 |
| UC-GOA-04 Edit goal | 9 | 4 | 4 | 0 | 1 | 11% | 1 | 1 | 7 | 0 |
| UC-GOA-02 Create strategic goal | 9 | 2 | 5 | 0 | 2 | 22% | 1 | 1 | 7 | 0 |
| UC-GOA-01 Accept proposed goal plan | 9 | 3 | 4 | 1 | 1 | 11% | 0 | 2 | 7 | 0 |
| UC-AUT-09 Change account password | 32 | 22 | 6 | 0 | 4 | 13% | 24 | 4 | 4 | 0 |
| UC-AUT-04 Log in account owner | 39 | 27 | 7 | 0 | 5 | 13% | 32 | 1 | 6 | 0 |
| Lifecycle: Task (`fn-lifecycle--Task`) | 8 | 0 | 7 | 0 | 1 | 13% | 0 | 8 | 0 | 0 |
| Lifecycle: Goal (`fn-lifecycle--Goal`) | 3 | 1 | 1 | 0 | 1 | 33% | 1 | 0 | 0 | 2 |
| Test scenarios: Owner task management | 26 | 11 | 2 | 0 | 13 | 50% | 0 | 13 | 0 | 13 |
| **Functional subtotal (16 pages)** | **299** | **167** | **62** | **2** | **68** | 23% | **168** | **45** | **63** | **23** |
| D: Architecture | 81 | 54 | 13 | 2 | 12 | 15% | 49 | 11 | 7 | 14 |
| D: Tasks Module (`component--modules-tasks`) | 43 | 35 | 0 | 2 | 6 | 14% | 26 | 2 | 5 | 10 |
| D: Key Flows | 13 | 2 | 0 | 1 | 10 | 77% | 0 | 2 | 4 | 7 |
| **Developer subtotal (3 pages)** | **137** | **91** | **13** | **5** | **28** | 20% | **75** | **15** | **16** | **31** |

### Overall

| | Stmts | CORRECT | WRONG | UNSUPPORTED | VAGUE | Cite OK | NEAR | WRONG | NONE |
|---|---|---|---|---|---|---|---|---|---|
| Functional | 299 | 167 (56%) | 62 (21%) | 2 (1%) | 68 (23%) | 168 (56%) | 45 (15%) | 63 (21%) | 23 (8%) |
| Developer | 137 | 91 (66%) | 13 (9%) | 5 (4%) | 28 (20%) | 75 (55%) | 15 (11%) | 16 (12%) | 31 (23%) |
| **All** | **436** | **258 (59%)** | **75 (17%)** | **7 (2%)** | **96 (22%)** | **243 (56%)** | **60 (14%)** | **79 (18%)** | **54 (12%)** |

Reading the numbers: the CORRECT share is inflated by long, mechanically extracted rule lists (UC-AUT-04/09, rules pages, the architecture endpoint table) that are individually true. The narrative parts readers rely on — goals, postconditions, preconditions, lifecycles, flows — are where the WRONG and VAGUE statements sit. The goal pages, both lifecycle pages and the Key Flows page are templated filler: they state almost nothing true beyond the operation name.

### 10 most damaging individual errors

| # | Page | Statement | What the code says | Evidence |
|---|---|---|---|---|
| 1 | Lifecycle: Task | "No change into or out of {blocked, cancelled, done, in_progress, inbox, todo} is found in code" (x6) + empty diagram | Status is set on create (default `inbox`), patched freely, toggled done/todo in the list; `done` sets `completed_at`, any other status clears it; DB enforces done <-> completed_at | `modules/tasks/schemas.py:20`, `modules/tasks/schemas.py:51`, `apps/web/src/modules/tasks/task-list.tsx:349`, `modules/tasks/public.py:515-522`, `modules/tasks/models.py:48` |
| 2 | UC-GOA-01 Accept plan | "No precondition", "No exception found in code", "No change to data or messages", "None found in code" | Goal must be `active` (409 `goal_inactive`), revision-fenced, idempotent by `proposal_id` + content hash (409 `idempotency_key_reused`), max 1000 manifests; creates tasks and milestones | `modules/goals/public.py:1016-1033`, `modules/goals/public.py:868-872`, `modules/goals/public.py:942-1005`, `apps/web/locales/en-us/taskGoal.json:152` |
| 3 | UC-TAS-01/02/03 | Postcondition "No change to data or messages found in code" | Create inserts a row (201); delete sets `deleted_at` and bumps revision; toggle changes status/`completed_at`/revision | `modules/tasks/public.py:427-446`, `modules/tasks/public.py:831-832`, `modules/tasks/public.py:639` |
| 4 | F-tasks + UC-TAS-03 | "Owners can mark a task's title and current state from the task list" | The list checkbox only toggles status `done` <-> `todo`; title is untouched ("Mark {title} {state}" is an aria-label template) | `apps/web/src/modules/tasks/task-list.tsx:348-349`, `apps/web/locales/en-us/taskGoal.json:79` |
| 5 | UC-GOA-02/04 + F-goals UC-GOA-05 | "None found in code" (rules) / "No exception found in code"; UC-GOA-02 "trigger not found in code" | Title 1-500, description/outcome <= 10000, progress 0-100, <=100 milestones+entities, unique IDs, no-op patch rejected, stale/exhausted revision 409; "Create goal" button exists | `modules/goals/schemas.py:33-98`, `modules/goals/public.py:657-672`, `modules/goals/routes.py:69-71`, `apps/web/locales/en-us/taskGoal.json:133` |
| 6 | UC-AUT-04 Login, E11 | "Rejected with 'Password must contain 12 to 128 characters' when the current password length is outside that range" | Login accepts any password 1-128; the 12-128 message belongs to bootstrap recovery / invitation staging | `core/auth/schemas.py:62`, `core/auth/recovery.py:30-31`, `core/auth/public.py:369-370` |
| 7 | UC-AUT-04 E6, BR-GEN-93 / UC-AUT-09 E5 | "Rejected with 'Invalid email identifier'" | Login swallows it and returns 401 "Email or password is incorrect"; change-password never validates an input email (stored-email check returns None -> 401 "Authentication required") | `core/auth/routes.py:359-364`, `core/auth/public.py:83-88` |
| 8 | Rules-auth BR-AUT-18 | "Sign-in fails with the message '_PASSWORD_INCORRECT'" | It is the reauthentication endpoint, not sign-in; the user sees "Password is incorrect" (code `password_incorrect`) | `core/auth/routes.py:630-645`, `core/auth/routes.py:68` |
| 9 | Rules-auth BR-AUT-11, BR-AUT-23; UC-AUT-04 step 6 | "rejected when the remaining attempt count is a positive integer"; backoff "has no defined condition or outcome"; backoff computed in the success flow | `remaining` is the lock TTL in seconds; lock = 2^(n-3) s after 3 free failures, cap 900 s, 1 h failure window, set only on failure; success deletes the counters | `core/auth/routes.py:194-205`, `core/auth/routes.py:176-178`, `core/auth/routes.py:216-226` |
| 10 | D: Architecture, Endpoints | "The evidence does not state a router prefix for them, so they are shown relative" (7 rows `/{task_id}`, `/{goal_id}`, `/{goal_id}/accept-plan`) | Prefixes are explicit: `/api/v1/tasks`, `/api/v1/goals` | `modules/tasks/routes.py:29-31`, `modules/goals/routes.py:28-30` |

Runners-up: Key Flows page is leaked LLM refusal text with no flows (`key_flows.md:17-43`); architecture web-module diagram edges invented (only real edge is goals -> tasks, `apps/web/src/modules/goals/types.ts:3`, drawn reversed); "emits task events" (`commit_with_replay(session, [], ...)` at `modules/tasks/public.py:475-477, 656-658, 847-849`; events only declared in `modules/tasks/descriptor.py:25`); BR-AUT-01 flagged "Inconsistency" although the back end also requires 12 (`core/auth/schemas.py:100`); "External clients can end a user's other sessions" (it is the signed-in user, own account only, `core/auth/routes.py:1237-1248`).

### 10 most important gaps (MISSING)

| # | Feature | Missing | Evidence |
|---|---|---|---|
| 1 | Goals | No business-rules page; no goal validation or state rule anywhere in the functional wiki | `modules/goals/schemas.py:12-98`, `modules/goals/public.py:549-551, 657-691, 906-934, 1016-1033` |
| 2 | Tasks | No "Edit task" use case; UC-TAS-01 traces only `createTask` although the same form calls `updateTask` | `apps/web/src/modules/tasks/task-form.tsx:212-214`, `apps/web/src/modules/tasks/task-detail.tsx:357-372`, `apps/web/locales/en-us/taskGoal.json:110` |
| 3 | Tasks | Field validation rules: title 1-500, description <= 10000, due_date XOR due_at, due_at needs offset, <=100 unique entity_ids, patch needs a field, title/status not clearable, completed_at only for done, timezone must be IANA | `modules/tasks/schemas.py:18-40, 57-82`, `modules/tasks/public.py:614, 627-629, 744-747`, `apps/web/src/modules/tasks/task-form.tsx:105-109, 287` |
| 4 | Tasks/Goals | Conflict handling content: 409 codes `stale_revision` / `revision_exhausted` with `current_revision`; UI reloads the current record, adopts its revision, keeps the draft | `modules/tasks/public.py:548-566`, `modules/tasks/routes.py:48-55`, `apps/web/src/modules/tasks/task-form.tsx:117-147`, `apps/web/src/modules/tasks/task-detail.tsx:158-185`, `apps/web/src/modules/tasks/task-list.tsx:344-366` |
| 5 | Tasks/Goals | Permissions: writes need workspace write; admin viewers read-only (no toggle/edit/delete); member without share gets 403; module can be switched off | `modules/tasks/routes.py:30-36`, `apps/web/src/modules/tasks/task-list.tsx:184`, `apps/web/src/modules/tasks/task-detail.tsx:357, 405`, `tests/unit/modules/tasks/test_scope.py:37-49` |
| 6 | Tasks | State/transition rules and side effects: done <-> completed_at, soft delete keeps a tombstone, revision +1 per write, linked goal progress re-computed, goal link must be an active goal | `modules/tasks/models.py:48`, `modules/tasks/public.py:515-522, 615-619, 641-655, 829-846`, `modules/goals/public.py:405-421` |
| 7 | Goals | Goal lifecycle (statuses active/completed/paused/cancelled; only active goals accept plans), automatic progress from milestones unless manual, hard delete that detaches linked tasks, milestone toggle operation | `modules/goals/schemas.py:12`, `modules/goals/public.py:296-302, 473-484, 822-829, 1016-1019`, `apps/web/src/modules/goals/goal-detail.tsx:65-66, 307` |
| 8 | Auth | Change password: current password must verify (403 "Password is incorrect"), confirmation must match, max 128, every session revoked and a new one issued | `core/auth/routes.py:670-690`, `apps/web/src/modules/account/change-password-dialog.tsx:72-73`, `core/auth/schemas.py:100` |
| 9 | Auth | Login: Origin check (403), per-minute window of the 5-per-IP cap, backoff formula, counters cleared on success, missing identifier = account 1, 503 "Sign-in is temporarily busy", session lifetime | `core/auth/routes.py:311-312, 154-173, 176-178, 216-226, 352-357, 381-384, 411` |
| 10 | Dev | Architecture omits the `core/workspaces` authorization layer, module gating, PostgreSQL/Redis, the realtime `commit_with_replay` commit path, and the goals <-> tasks reconciliation call path; Key Flows has no flows at all | `modules/tasks/routes.py:14, 30`, `modules/tasks/public.py:37, 462-470`, `core/workspaces/dependencies.py:9-10`, `core/auth/routes.py:84-90`, `core/realtime/service.py:908` |

---

## A. Functional pages — detail

### A1. Owner task management (`fn-feature--cap-38ee0e6f.md`)

Statement findings (only non-CORRECT listed with evidence; CORRECT ones summarised):

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Owners manage tasks: list, view, create, edit, delete | C | routes.py:63-195 | NEAR (api.ts:85, :29 only list+delete) |
| 5 | "mark a task's title and current state from the task list" | W | Toggle sends `{status: done ? 'done' : 'todo'}` only — `apps/web/src/modules/tasks/task-list.tsx:348-349` | WRONG (api.ts:72) |
| 5 | Edits protected by revision-based conflict handling | C | public.py:548-566 | NEAR |
| 5 | Conflict -> conflict outcome | C | routes.py:48-55 | OK |
| 5 | Revision numbers whole within range | C | routes.py:183 (also cites `modules/goals/schemas.py:76` — goal code used as task evidence) | OK |
| 5 | Delete/submit reports missing, conflict, invalid input | C | routes.py:43-60 | WRONG (cites api.ts) |
| 5 | List limit 1-100; q <= 300 | C, C | routes.py:77, 79 | OK, OK |
| 5 | "Together, these controls help owners keep accurate task records…" | V | | NEAR |
| 15-18 | UC table rows TAS-02/03/01 | C x3 | | OK |
| 18 | UC-TAS-04 "Review current task" (query, cites `fetchTasks`/`getTask`) | V | The button only navigates to the conflicted task — `task-list.tsx:243-244`; no API call | WRONG |
| 27-30 | UC-TAS-04 Goal "not stated", Actors "not determined" | V, V | | WRONG |
| 29 | Trigger "Review current task on task list" | C | `taskGoal.json:159`, `task-list.tsx:244` | WRONG (api.ts) |
| 34 | "No precondition found in code" | W | Button exists only after a 409 on the completion toggle — `task-list.tsx:226-246, 360-366` | WRONG |
| 38 | Step 1 open list, choose "Review current task" | C | | WRONG |
| 39 | Step 2 "checks that exc allows the action (ValidationError … ValueError)" | W | Unrelated: those are list-filter/route errors; the button calls `onSelectTask` — `task-list.tsx:243` | OK (lines hold the quoted errors) |
| 43-46 | 4x `the system shows ""` | V x4 | | OK |
| 50 | No change to data | C | query | NEAR |
| 54-62 | 8 rule bullets (cursor <= 512 mislabeled **BR-ACC-02**, limit, q, timezone, 409/404/422 mapping, filter ValidationError) | C x8 | True but belong to list endpoint, not this action | OK |
| 66 | Screen task list | C | | OK |
| 78-80 | Screens table: task detail, **"Could not save the task changes."**, task list | C, W, C | The middle row is the error string `task.writeFailed` — `taskGoal.json:24` | NONE, NONE, OK |

MISSING (tasks feature): see gaps 2-6 above, plus: list views/filters as a use case (`modules/tasks/public.py:687-733`, `task-list.tsx` view select); default status differs between API (`inbox`, `modules/tasks/schemas.py:20`) and form (`todo`, `apps/web/src/modules/tasks/task-form.tsx:248`); agent tools `tasks.list/create/update/complete/delete` with approval (`modules/tasks/tools.py:135-165`, `modules/tasks/descriptor.py:27-33`).

### A2. Strategic goal management (`fn-feature--cap-78d6abac.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | "one place in the web app to view and organize their strategic goals" | V | | NEAR |
| 5 | Create / change from detail / remove from detail / load next page | C x4 | api.ts:44, 56, 69, 13 | OK x4 |
| 5 | "accept an **AI-proposed** goal plan … applied to their goals" | U | Nothing in slice says the proposal is AI-made; it is passed in as gadget input (`apps/web/src/modules/dashboard/gadgets/goals-gadget.tsx:64`); `modules/goals/tools.py:3` says plan proposals are not an agent tool. It materialises tasks+milestones under one goal (`apps/web/src/modules/goals/api.ts:77`) | OK |
| 5 | "create, refine, and retire … bring in AI-proposed plans" | V | | NEAR |
| 15-19 | UC table (5 rows) | C x5 | | OK x5 |
| 28-35 | UC-GOA-05 Goal not stated / Actors / precondition none | V x3 | | NEAR x3 |
| 30, 39 | Trigger, step 1 | C, C | `apps/web/src/modules/goals/goal-list.tsx:201, 239` | WRONG, WRONG (api.ts) |
| 43 | "No exception found in code" | W | 422 on limit/q/cursor bounds `modules/goals/routes.py:69-71`; load failures shown in `goal-list.tsx` | WRONG |
| 47 | No change to data | C | | OK |
| 51 | "None found in code" (rules) | W | `modules/goals/routes.py:69-71` (limit 1-100, q <= 300, cursor <= 512) | WRONG |
| 55 | Screen goal list | C | | WRONG (api.ts) |
| 67-69 | Screens: detail, list, proposal review | C x3 | | NONE x3 |

No business-rules page exists for this capability. MISSING: gaps 1, 4, 5, 7 above; goal list status filter/search (`modules/goals/routes.py:62-83`); milestone completion toggle (`apps/web/src/modules/goals/goal-detail.tsx:65-66, 307`); manual vs automatic progress (`apps/web/src/modules/goals/goal-form.tsx:217-224, 277-287`).

### A3. Account authentication and session management (`fn-feature--cap-fc749882.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | "sign in securely to their personal goal and task workspace and control who can access their account" | V | | NONE |
| 5 | Password or Google sign-in; session issued after eligibility checks | C | routes.py:294-418, 886-924 | WRONG (dialog:39, routes:1256 revoke) |
| 5 | Session removed only after access and CSRF checks | C | routes.py:1186-1201 | NEAR |
| 5 | Reauth missing / future / > 5 min refused | C | routes.py:425-430 | OK |
| 5 | "**External clients** can also end a user's other sessions" | W | Signed-in user, own account only (`require_account_write`) — `core/auth/routes.py:1237-1248` | OK |
| 5 | Unlink Google only after recent reauth and if another sign-in method remains | C | routes.py:1141-1147 | NEAR |
| 5 | Unlinked identity rejected | C | routes.py:1144-1145 | OK |
| 5 | "Otherwise, requests are rejected." | V | | WRONG |
| 5 | Google sign-in / invitation start accepted only when checks pass | C (omits `link` purpose, routes.py:733-739) | | NEAR |
| 5 | Allowed origins must send a valid form token | C | routes.py:719-722 | OK |
| 5 | Change password after checks; new password >= 12 | C (omits current-password check) | | OK |
| 5 | "When a request receives a conflict response, the system retries it only while attempts remain" | W | Not a request retry: an internal DB-lock retry (8 attempts, 50 ms steps) during CSRF rotation in `GET /session` — `core/auth/routes.py:545-569, 1179` | OK |
| 5 | Missing-token invariant is a technical safeguard | V | | OK |
| 15-23 | UC rows AUT-08/01/04/05/07/09 | C x6 | | OK x6 |
| 17, 18, 21 | UC rows AUT-02, 03, 06 with actor "External client" | W x3 | Driven by the in-slice account UI — `apps/web/src/modules/account/google-link.tsx:113-133` | OK x3 |
| 29 | Screen "screen:Password changed. Other sessions were signed out." | W | That is the success status string `account.json:29`; the screen is the change-password dialog | OK |
| 33-34 | Data: Login Session, Account Owner | C, C | `core/auth/models.py:65`, `:19` | OK, OK |
| 35 | Data: "identity" | V | | NONE |

Rules page (`fn-rules--cap-fc749882.md`), 23 rules + 1 flag:

| Rule | Class | Evidence / note |
|---|---|---|
| BR-AUT-01 (>= 12) | C; its **"Inconsistency" flag is W** | Back end also 12: `core/auth/schemas.py:100`; max 128 not stated |
| BR-AUT-02, 03, 04, 05, 10, 12, 13, 14, 15, 17, 19, 22 | C | cited lines verified |
| BR-AUT-06, 07, 16, 20, 21 | V ("could not be worded") | They are: link start without session -> 401 (`routes.py:736-737`); revoking the current session -> 409 "Use logout to end the current session" (`routes.py:1266-1267`); no password -> 409 "Cannot remove the last sign-in method" (`routes.py:1146-1147`); invitation requires multi-workspace -> 403 (`routes.py:725-726`); Redis state not stored -> 503 (`routes.py:763-764`) |
| BR-AUT-08 | W | Lock retry, see above, `core/auth/routes.py:545-569` |
| BR-AUT-09 | V | internal invariant, not a business rule |
| BR-AUT-11 | W | "remaining" = lock TTL seconds, `core/auth/routes.py:194-205` |
| BR-AUT-18 | W | Reauthentication, message "Password is incorrect", `core/auth/routes.py:630-645, 68` |
| BR-AUT-23 | W | Formula exists, `core/auth/routes.py:176-178, 222-226` |

All 23 rule citations land on the right lines (best-cited page in the sample).

MISSING (auth): gaps 8 and 9; session list limited to 100 unexpired, newest first (`core/auth/routes.py:1208-1234`); `GET /session` rotates CSRF when stale and returns `isInstanceAdmin` (`core/auth/routes.py:1153-1184`); Google state TTL 300 s and binding cookie (`core/auth/routes.py:752-777`); auth is split over three overlapping capability pages (`cap-9056fbe1`, `cap-e4115d2f`, `cap-fc749882`).

### A4. Business rules: Owner task management (`fn-rules--cap-38ee0e6f.md`)

All 10 rules CORRECT and cited correctly (BR-TAS-02 additionally cites `modules/goals/schemas.py:76`, which is `GoalUpdate`, not a task rule). The page is accurate but thin: 6 of 10 rules are query-parameter bounds and 4 restate the exception-to-status mapping without the status code (404/409/422), the conflict codes, or `current_revision`. Nothing on payload validation, state, permissions or side effects (gaps 3-6).

### A5. Use cases — tasks

**UC-TAS-02 Delete task** — W: "No precondition" (confirm dialog bound to id+revision, owner verified, not admin viewer: `apps/web/src/modules/tasks/task-detail.tsx:209-245, 405`); W: "No change to data or messages" (soft delete + revision bump `modules/tasks/public.py:831-832`; message "Task revision is stale; no deletion was replayed." `taskGoal.json:17`). V: Goal ("checks that exc allows the action"), Actors, 3x `shows ""`. Main flow skips: confirm dialog, soft delete, goal progress reconcile (`public.py:833-846`), cache invalidation and close (`task-detail.tsx:283-295`), 409 review-and-retry (`task-detail.tsx:158-185, 382-395`). Trigger/screen cite `api.ts:85` instead of `task-detail.tsx`.

**UC-TAS-01 Submit task form** — W: Trigger "action handle submit on Could not save the task changes." (error string as screen); W: "No precondition" (title required, due instant must carry an offset, `canSave`: `task-form.tsx:284-289`); W: "No change to data" (201 + row insert `public.py:427-446`); W: Screen "Could not save the task changes.". V: Goal (garbled), Actors, 3x `shows ""`. Skips: create vs edit branch (`task-form.tsx:212-214`), payload trimming/entity parsing (`:200-209`), cache invalidation (`:216-221`), 409 draft retention (`:117-147`).

**UC-TAS-03 Mark task state** — W: Goal "marks a task's title and state" (`task-list.tsx:348-349`); W: "No precondition" (checkbox disabled for admin viewer or while pending, `task-list.tsx:184`); W: "No change to data" (status, `completed_at`, revision `public.py:515-522, 639`). V: Trigger and step 1 "Mark {title} {state}" (unrendered template `taskGoal.json:79`), step 2 garbled, 3x `shows ""`, Actors. Skips: 409 -> reload latest and show "Review current task" (`task-list.tsx:357-366`).

### A6. Use cases — goals

All three are one-step templates. **UC-GOA-01**: Goal U ("AI-proposed"), Precondition W, Exceptions W, Postcondition W, Rules W (`modules/goals/public.py:1016-1033, 868-872, 942-1005`, `modules/goals/schemas.py:171-198`); skips the confirm dialog ("This writes {tasks} proposed task(s) and {milestones} milestone(s)…" `taskGoal.json:152`), receipt with created task IDs and replay flag (`proposal-review.tsx:86-93`), 409 review (`proposal-review.tsx:98-139`). **UC-GOA-02**: "trigger not found in code" W (`taskGoal.json:133`, `goal-form.tsx:320`); precondition/exception/postcondition/rules W (`goals/schemas.py:28-59`, `goals/public.py:549-551`); step 1 "opens and chooses" V. **UC-GOA-04**: precondition/exception/postcondition/rules W (`goals/public.py:657-691`, `goals/schemas.py:62-107`, `goal-form.tsx:235, 371`). Every citation in these three pages points at the one `api.ts` line (21 of 27 classed CITE_WRONG).

### A7. Use cases — auth

**UC-AUT-09 Change password** (32 statements). W: Trigger (success string as screen); "No precondition" (needs signed-in session with write access, `core/auth/routes.py:655`); step 2 lists an "email format" check that does not occur and omits the current-password check (`core/auth/routes.py:670-671`); E5 and BR-GEN-93 "Invalid email identifier" (see error 7); Screen. Rest (rate limit, session, CSRF, account-eligibility, must-differ, session rotation) CORRECT and well cited. Missing: current password wrong -> 403 "Password is incorrect"; confirm-mismatch rule (`change-password-dialog.tsx:72-73`); 429 -> "too many" message (`:49-51`); max 128.

**UC-AUT-04 Log in** (39 statements). W: "No precondition" (needs allowed Origin and a CSRF cookie from `GET /csrf`, `core/auth/routes.py:311-316`); step 6 backoff on the success path (`routes.py:216-218`); E6 / BR-GEN-93 "Invalid email identifier" (`routes.py:359-364`); E11 12-128 (`core/auth/schemas.py:62`); BR-AUT-11, BR-AUT-23. CITE_WRONG: step 2 and BR-GEN-31 cite `account-deletion.tsx:102` and `google_schemas.py:27` (a delete-account field and `ReauthenticateRequest`) instead of `core/auth/schemas.py:62-63`. Missing: Origin 403, 503 busy (`routes.py:376-384`), identifier omitted -> account 1 (`routes.py:352-357`), cookie issuance and session lifetime (`routes.py:404-417`), audit events.

### A8. Lifecycles and tests

**Lifecycle: Task** — 7 W (each state "no change found", plus the "No transition into these states" note), 1 V; cites `types.ts:9-23` (the `Task` type; the status union is `types.ts:4`). Real transitions: create (any status, default inbox), patch (any status), toggle done<->todo, done sets/keeps `completed_at`, others clear it, delete sets `deleted_at` (status kept) — see error 1.
**Lifecycle: Goal** — diagram `[*] --> active` is the only content (C, default `modules/goals/models.py` status `active`); States section empty (W: `completed`, `paused`, `cancelled` exist, `modules/goals/schemas.py:12`); no transitions though any status can be patched (`schemas.py:73`) and accept-plan requires `active` (`public.py:1016`).
**Test scenarios: tasks** — all 13 scenario/expected cells are V ("the postconditions hold", "; no data changed"). Coverage "no matching test found" is W for TS-UC-TAS-01-01 and -01-04: `tests/unit/modules/tasks/test_schemas.py:28` (create minimal) and `:51-75` (invalid create input) exist. No scenario for edit, list views, permissions, or the 409 review flow.

---

## B. Developer pages — detail

### B1. Architecture (`architecture.md`)

Structural defects: three "Purpose and Scope" sections and two H1 "Architecture" headings (lines 3, 13, 58, 130); truncated text at lines 82 ("S"), 128, 134, 156.

| Line | Statement | Class | Evidence |
|---|---|---|---|
| 5, 15, 60, 134 | "goal management with AI plan review" | U | see A2 |
| 5 | core/auth provides the dependencies features rely on "for … account deletion" | U | features supply erasure tables; they do not call deletion dependencies |
| 9 | "Each feature module depends on `core/auth` for these FastAPI dependencies" | W | Routes use `core.workspaces.dependencies` (`modules/tasks/routes.py:14`), which wraps core/auth (`core/workspaces/dependencies.py:9-10`); the workspace layer is never named |
| 43-46 | Web edges account->goals (4), goals->account (3), tasks->account (1), tasks->goals (2) | W x4 | No imports between these web modules except `apps/web/src/modules/goals/types.ts:3` (goals -> tasks), which the diagram draws reversed |
| 47-48 | goals <-> tasks backend edges | C x2 | `modules/tasks/public.py:466, 643, 834`; `modules/goals/public.py:693, 821` |
| 86 | "does not state a router prefix" | W | `modules/tasks/routes.py:29-31`, `modules/goals/routes.py:28-30` |
| 93-94, 105-108, 120 | 7 endpoint rows with relative paths | W x7 | same |
| 92-119 | other 21 endpoint rows | C x21 | all 15 auth + 3 deletion routes present and correct |
| 123-128 | goal/task persistence paragraphs | C | create/update/delete cited to agent `tools.py` lines (CITE_WRONG) |
| 149 | "Administrator task completion" permission row | V | it is a disable for admin viewers (`task-list.tsx:184`) |

MISSING: workspace authorization layer and admission (`core/workspaces/dependencies.py`, `modules/tasks/public.py:91-114`); module gating (`modules/tasks/routes.py:30`); router registration through descriptors (`modules/tasks/descriptor.py:37`); PostgreSQL (JSONB/check constraints `modules/tasks/models.py:37-55`); Redis for auth throttling and Google state (`core/auth/routes.py:84-90, 148-173, 752-756`); realtime commit/outbox (`core/realtime/service.py:908`); account-deletion worker (`core/auth/deletion_worker.py`); goals <-> tasks reconciliation call path (`modules/tasks/public.py:462-470`, `modules/goals/public.py:486-537`); no edges at all to `core/auth` in the diagram.

### B2. Tasks Module (`component--modules-tasks.md`)

Most accurate page in the sample (no WRONG statements), but: duplicated Purpose/Responsibilities sections (lines 19, 59); three truncations ("The module exposes five H" line 89, "also read t" line 125, "An update" line 132); "Sources: none labeled" (line 23).

| Line | Statement | Class | Evidence |
|---|---|---|---|
| 21, 61, 70 | "produces task events" / "Emit task events (`task.created` …)" | U | only declared in `modules/tasks/descriptor.py:25`; every commit passes an empty replay list (`modules/tasks/public.py:475-477, 656-658, 847-849`) |
| 39 | `_apply_task_view` handles inbox, today, upcoming | C (omits `blocked`, `completed`, `public.py:706-710`) | |
| 106-108 | Create/Update/Delete rows | C | cited to `tools.py` agent wrappers instead of `public.py:448-484, 569-665, 776-853` (CITE_WRONG x3) |
| 25 | routes mounted under `/api/v1/tasks`; delegation | C | cited to `models.py` (CITE_WRONG) |

MISSING: the update call path and lock order (goal locks -> task row -> entity fences, `public.py:569-665`); create path with goal reconciliation (`public.py:448-484`); `TaskConflict` codes and `MAX_REVISION` (`public.py:117, 265-273, 548-566`); DB check constraints and indexes (`models.py:37-81`); goal FK `ON DELETE SET NULL` (`models.py:96`); `_call` status mapping is mentioned but the error-handling section is cut off before update/delete/conflict errors; `seed.py` demo data and `erasure.py` role only listed.

### B3. Key Flows (`key_flows.md`)

Not a page: after a 3-paragraph intro, lines 17-43 are the model's refusal ("I can't write this page yet because the `<context>` block is empty…") leaked into the output. No Main Flows section, no task flow at all, Entry Points truncated at line 15, Error Handling and State Changes say there is no content. 10 of 13 statements VAGUE (77%); "review of AI-generated plan proposals" U. MISSING: everything a flow page needs — login, change password, task create/update/delete with goal reconciliation, goal update/delete, accept plan, account deletion (`core/auth/deletion_routes.py:84-134`, `core/auth/deletion_worker.py`).
