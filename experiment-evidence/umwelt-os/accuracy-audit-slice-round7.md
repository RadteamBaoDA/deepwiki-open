# Accuracy audit, round seven (slice16 vs slice15)

Source of truth: `RadteamBaoDA/Umwelt-OS` at `31d120c` (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`; HEAD verified; three modified scripts in the working tree are not read).
Pages: `slice16-functional_pages/` (new) against `slice15-functional_pages/` (round-six recheck).
Audit date: 2026-12-11. Read only. No `.env` read. No page or repo changed. This file is the only output.
Paths are repository-relative (`modules/tasks/…`, `modules/goals/…`, `core/auth/…`); `web/` = `apps/web/src/modules/`.

## Scope and method

- Classes C / W / U / V, counting rules and the 18-page sample are those of round six (`accuracy-audit-slice-round6.md`, Scope) and its recheck (`accuracy-audit-slice-round6-recheck.md`).
- Units as in the recheck: an exception row (When + Result) is one statement, a filled "Shown to the user" cell a second; one per sequence arrow / `opt` / `break` arm; listed BR IDs on a UC page are one statement each (the recheck's page totals include them). Meta notes ("N more exceptions"), headings, Traceability and test-link lines are not counted.
- Because UC ids, titles and the feature grouping changed, every sample page was re-read and re-counted in full (not only the changed statements). Where a statement is textually unchanged I kept the recheck's class, even where I would judge it differently today (noted once, e.g. `BR-GOA-100`).
- Step-1 classes: FIXED-CORRECT, REMOVED (gone, rightly), REMOVED-BUT-REAL (gone, but a user can trigger it), STILL-WRONG, CHANGED-STILL-WRONG, NOW-VAGUE.

### Page mapping (matched by endpoint / client function)

| Recheck sample page (slice15) | slice16 page | Endpoint / function |
|---|---|---|
| F: tasks `fn-feature--cap-81273fd8` + F: goals `fn-feature--cap-3f0d8680` | merged into **F: Goal and task planning** `fn-feature--cap-3f0d8680` | list/get tasks now UC-GOA-10; get goal UC-GOA-11; list goals UC-GOA-09 |
| F: auth `fn-feature--cap-fc749882` | same key, "Account authentication and session management" | change password moved to `fn-feature--cap-9056fbe1` |
| R: tasks `fn-rules--cap-81273fd8` + R: goals `fn-rules--cap-3f0d8680` | merged `fn-rules--cap-3f0d8680` (110 rules, all renumbered BR-GOA-01…110) | — |
| R: auth `fn-rules--cap-fc749882` | same key (30 rules, renumbered) | change-password rules moved to `fn-rules--cap-9056fbe1` (BR-OWN-*) |
| Delete task UC-TAS-03 | UC-GOA-05 | `DELETE /api/v1/tasks/{id}`, `deleteTask` |
| Create task UC-TAS-02 | UC-GOA-03 | `POST /api/v1/tasks`, `createTask` |
| Mark task UC-TAS-04 | UC-GOA-07 "Mark task state" | `PATCH /api/v1/tasks/{id}` from task list |
| Update task UC-TAS-05 | UC-GOA-08 "Update a task" | `PATCH /api/v1/tasks/{id}` from task form |
| Update goal UC-GOA-03 | UC-GOA-06 | `PATCH /api/v1/goals/{id}`, `updateGoal` |
| Create goal UC-GOA-01 | UC-GOA-02 | `POST /api/v1/goals`, `createGoal` |
| Accept plan UC-TAS-01 | UC-GOA-01 "Accept proposed goal plan" | `acceptPlan` |
| Change password UC-AUT-10 | UC-OWN-03 | `POST /api/v1/auth/password`, `useChangePassword` |
| Login UC-AUT-05 | UC-AUT-04 (title is now the raw "POST /api/v1/auth/login Login Session") | `POST /api/v1/auth/login` |
| Lifecycle: Task, Goal | same files | — |
| Tests: tasks `fn-tests--cap-81273fd8` | merged `fn-tests--cap-3f0d8680`; counted only the rows of the six task UCs (GOA-01, 03, 05, 07, 08, 10 = 65 rows) so the unit set stays comparable | — |

Other pages used for step 2 (non-sample): UC-ACC-03 → UC-GOO-01 (Google callback), UC-AUT-04 → UC-GOO-02 (unlink), UC-AUT-07 → UC-AUT-06 (reauthenticate), UC-AUT-06/08/09 → UC-AUT-05/07/08, UC-GOA-02 → UC-GOA-04 (delete goal), UC-ACC-04/05 → UC-ACC-03/04; the rest keep their id.

## Step 1: every item of the previous lists

| # | Previous statement (short) | slice16 | New text / evidence |
|---|---|---|---|
| 1 | Delete: Note "status set from request" | REMOVED | Note gone (`UC-GOA-05` diagram). Delete takes no status (`modules/tasks/public.py:776-853`). |
| 2-4 | Delete: ≤2-goals break/E2/reconcile | REMOVED | Still absent. |
| 5 | Create: Side effects (conditional) Goal | CHANGED-STILL-WRONG | Now "Goal (milestones, progress, revision) when milestones or progress changed" (`UC-GOA-03:11`). A new task id is never in any milestone and progress is recomputed from unchanged milestones, so `changed` stays false (`modules/goals/public.py:516-526`). |
| 6, 8, 9, 11 | Create: ≤2 goals, reconcile, idempotency scope | REMOVED | Still absent. |
| 7 | Create: step 10 "may update the Goal" | CHANGED-STILL-WRONG | `UC-GOA-03:63` same template text as item 5; same evidence. |
| 10 | Create: postcondition | CHANGED-STILL-WRONG | `UC-GOA-03:81`, same. |
| 12-17 | Mark/Update: ≤2-goals rows | REMOVED | Still absent. |
| 18 | Update goal E6 "at most 100 unique milestone tasks … or repeat" | REMOVED | Row gone; IDs are de-duplicated (`goals/public.py:609-611`) and milestones ≤100 (`goals/schemas.py:74`). |
| 19 | Update goal E9 lookup ≤100 | REMOVED | Row gone (bounded by the same 100). |
| 20 | Update goal BR list "or repeat" | REMOVED | BR-GOA-67 not in UC-GOA-06's list. |
| 21 | Accept E14 task due XOR message | FIXED-CORRECT | E3 "422: proposal due_date and due_at are mutually exclusive" (`goals/schemas.py:194-195`). |
| 22, 24-28 | (removed in recheck) | REMOVED | Still absent. |
| 23 | Accept BR list: task due XOR rule | CHANGED-STILL-WRONG | BR-GOA-85 (right) is now listed, but BR-GOA-78 (`TaskCreate`, `tasks/schemas.py:37-38`) is still listed; it never reaches the user on this path. |
| 29 | Login step 9 "calculates the delay" | FIXED-CORRECT | Main-flow step gone; E7 Result "401: …; the system then recalculates delay" (`core/auth/routes.py:323-326, 216-227`). |
| 30 | Login E6 "Authentication state changed" | CHANGED-STILL-WRONG | When reworded ("owner lock is busy…"); the user gets 503 "Sign-in is temporarily busy; retry shortly" (`routes.py:375-385`). |
| 31, 32 | Login invalid email rows | FIXED-CORRECT | E7 "401: Email or password is incorrect" kept. |
| 33 | Login E11 "Password must contain 12 to 128" | REMOVED | Gone; the check is only on the CLI recovery path (`scripts/account_deletion.py:39`). |
| 34 | Login BR-GEN-57 (55P03) listed | CHANGED-STILL-WRONG | Now BR-GEN-48, same claim (`fn-rules--cap-gen`). |
| 35 | F: tasks prose "≤100 unique IDs" | REMOVED | Still absent. |
| 36 | UC-TAS-06 break "Invalid task filters" (fixed in recheck) | REMOVED-BUT-REAL | Break arm gone from UC-GOA-10; a naive `due_at_from` query gives 422 "Invalid task filters" (`tasks/routes.py:84-107`, `tasks/schemas.py:162-168`). Regression. |
| 37 | UC-TAS-06 step 1 raw list | NOW-VAGUE | "chooses "Review current task or fetch tasks"": readable, but "fetch tasks" is a function, not a label (`web/tasks/task-list.tsx:244, 302`). |
| 38 | UC-TAS-06 E1 filter message (fixed in recheck) | CHANGED-STILL-WRONG | Moved to "Consistency checks on stored data" C1 (`fn-feature--cap-3f0d8680:250`). It is a request check (same evidence as 36). Regression. |
| 39 | F: tasks BR-TAS-48 listed | FIXED-CORRECT | UC-GOA-10 lists BR-GOA-93 "Invalid task filters (HTTP 422)". |
| 40, 46 | Mock "Mark" buttons | REMOVED | Still absent. |
| 41, 43 | get/list goal lookup break arms | REMOVED | Gone from the diagrams. |
| 42, 44 | get/list goal lookup E rows | FIXED-CORRECT | Now C2 stored-data rows on UC-GOA-11 / UC-GOA-09. IDs come from stored milestones, de-duplicated (`goals/public.py:305-314`, `tasks/public.py:916-917`). |
| 45 | Task form Title rule | FIXED-CORRECT | Title: BR-GEN-27, BR-GOA-31 (`web/tasks/task-form.tsx:54`, `web/goals/goal-form.tsx:171`). |
| 47 | ER Task–Goal | FIXED-CORRECT | `e2 }o--o| e1` kept (`tasks/models.py:95`). |
| 48 | Map: change password R Owner | FIXED-CORRECT | Now on `fn-feature--cap-9056fbe1`: `u3 -->|"U"| "AuthSession , Owner"` (`routes.py:676-688`). |
| 49 | R: tasks BR-TAS-48 message | FIXED-CORRECT | BR-GOA-93 "Invalid task filters" (`fn-rules--cap-3f0d8680:106`). |
| 50 | R: goals "or repeat" | STILL-WRONG | BR-GOA-67 (`fn-rules--cap-3f0d8680:80`) still "or repeat a task"; same evidence as 18. |
| 51-58 | Tests: ≤2 goals / reconcile | REMOVED | Still absent. |
| 59 | Test 01-15 task due XOR | FIXED-CORRECT | TS-UC-GOA-01-04 expects the proposal message. |
| 60 | Test 01-16 "goal_id must identify an active goal" | REMOVED | No test row for E18 any more (correct: pre-empted under the goal lock, `goals/public.py:1016-1019`). |
| 61 | Test 01-18 "Server-generated accepted task ID…" | STILL-WRONG | TS-UC-GOA-01-20 unchanged. `TaskConflict` is not mapped by the goals route (`goals/routes.py:38-58`), so the API returns 500 "The request could not be completed" (`core/errors.py:357-372`); the UI shows "Could not accept this proposal…" (`web/goals/proposal-review.tsx:117`). |
| 62-72 | Coverage "—" cells | NOW-VAGUE | Every coverage cell is still "—". |
| L1 | Owner: "records do not state what triggers return to active" | FIXED-CORRECT | "The state changes from disabled to active." (`core/auth/recovery.py:80`). |
| L2 | Deletion phase: only `complete` | CHANGED-STILL-WRONG | Wrong sentence replaced by a correct one ("set to complete in: Run background account deletion sweeps"), but the state list still holds only `complete`; phases queued→auxiliary→…→verify→complete exist (`core/auth/deletion_cleanup.py:201-238`). |
| L3 | Phase: "from any earlier state" | REMOVED | Gone. |
| L4 | Phase: hedge "no other state changes" | NOW-VAGUE | Replaced by another hedge: "The order of these states is not determined from the code." |
| L5 | Phase: `ANY --> complete` | REMOVED | No ANY edges. Nothing replaces the real chain (see step 4). |
| L6 | Status: `ANY --> running` | FIXED-CORRECT | `queued --> running`, `failed --> running` (`deletion_worker.py:84-96`). |
| L7 | Status: `ANY --> succeeded` + "success from any state" | FIXED-CORRECT | `running --> succeeded` only (`deletion_worker.py:53, 117-121`); sentence gone. |
| R1 | Update goal E3 Shown = goal *delete* text | REMOVED | Wrong text gone, but the Shown cell of E9 (409) is now empty although the form shows `goal.conflictDraftRetained` (`web/goals/goal-form.tsx:116, 371`). |
| R2 | Matching break arm | REMOVED | Arm gone. |
| R3 | Accept E4 "Accepted task manifest exceeds 100 entries" | STILL-WRONG | Now E9 (`UC-GOA-01:77`). Manifest task IDs come from a stored proposal of ≤100 tasks (`goals/schemas.py:174`, `tasks/public.py:869-870`). |
| R4 | Accept E15 "goal_id must identify an active goal" | NOW-VAGUE | Now E18 "… Normally pre-empted by E10." Direction right; it is always pre-empted (same locked goal, `goals/public.py:1016-1019` before `tasks/public.py:400-406`). |
| Loss | Password-mismatch rule not on the mock | FIXED-CORRECT | "Confirm new password | BR-GEN-02" (`fn-feature--cap-fc749882`; `web/account/change-password-dialog.tsx:72, 127-134`). |
| Loss | Checkbox disabled condition | REMOVED-BUT-REAL (still) | Task list mock: "Mark {title} {state} | checkbox | —"; real `disabled={isAdminViewer \|\| toggleMutation.isPending}` (`web/tasks/task-list.tsx:184`). |
| Loss | Correct limits gone from prose | FIXED-CORRECT | Field Limits tables now give description ≤10000, cursor ≤512, new password ≥12 (`fn-feature--cap-9056fbe1`). |
| New V | UC-GOA-01/03 template Goal sentence | NOW-VAGUE (still) | "The system creates Goal." / "The system updates Goal." |
| New V | Goals map template Goal cells | NOW-VAGUE (still) | UC table: Goal empty on UC-GOA-04, 09, 10, 11. |
| New V | UC-TAS-05 step 5 "verifies task" | NOW-VAGUE | Now "The system checks the request." (UC-GOA-08 step 5). |
| New V | UC-TAS-01 step 7 "recalculates completed at" | NOW-VAGUE | Unchanged (UC-GOA-01 step 7). |
| New V | UC-AUT-07 Goal `_PASSWORD_INCORRECT` | FIXED-CORRECT | UC-AUT-06 Goal "The system updates Login Session." (`routes.py:646`). |
| New V | F: auth prose "- … - …" | FIXED-CORRECT (form) | Now a paragraph; its second sentence is V (Google start does not update the session; the callback issues it, `routes.py:1110-1127`). |

Counts, main 72: FIXED-CORRECT 12, REMOVED 38, REMOVED-BUT-REAL 1, STILL-WRONG 2, CHANGED-STILL-WRONG 7, NOW-VAGUE 12.
L1-L7: FIXED 3, REMOVED 2, CHANGED-STILL-WRONG 1, NOW-VAGUE 1. R1-R4: REMOVED 2, STILL-WRONG 1, NOW-VAGUE 1.
All 83: FIXED 15, REMOVED 42, REMOVED-BUT-REAL 1, STILL 3, CHANGED-STILL 8, NOW-VAGUE 14.
Losses: 2 fixed, 1 still lost. New V: 1 fixed (+1 in form), 4 still V.

## Step 2a: exception rows in slice15 that are gone or moved in slice16

21 dropped/moved rows checked against the code.

| slice15 row(s) | slice16 | Right? | Evidence |
|---|---|---|---|
| UC-ACC-03 (Google callback) 6 rows: Authentication required, Authentication state changed, CSRF protection is not configured, Invalid email identifier ×2, Reauthentication required | UC-GOO-01 one row "Redirect to sign-in with error" | right (6) | Callback catches `HTTPException` and redirects 303 (`core/auth/routes.py:1046-1075, 1122-1127`); `_csrf_signature` raises `HTTPException` (`dependencies.py:57-58`), so also redirected. |
| Login E11 "Password must contain 12 to 128" | gone | right | Only on CLI recovery (`scripts/account_deletion.py:39`). |
| Reauthenticate same message | gone | right | same. |
| UC-OWN-01 same message (validator) | gone | right | `SetupRequest` `Field(min_length=12, max_length=128)` (`schemas.py:35`) rejects first; envelope message differs. |
| Update goal E6, E9 (≤100 / repeat; lookup) | gone | right (2) | Step 1 items 18, 19. |
| UC-TAS-06 E1 "Invalid task filters" | moved to stored-data C1 | **REMOVED-BUT-REAL** | Step 1 items 36, 38. |
| Delete task E2 lookup, delete goal E1 lookup | C2 stored-data rows | right (2) | IDs come from stored links; lookup failure needs corrupt data. |
| Mark / Update E6 "task revision exhausted" | C1 stored-data | right (2) | `expected_revision` ≤ max and must equal stored revision (`tasks/public.py:547-566`); only a stored max can trigger it. |
| Accept "due_date and due_at…" (TaskCreate text) | proposal message | right | `goals/schemas.py:194-195`. |
| Reauthenticate `_PASSWORD_INCORRECT` | "Password is incorrect" | right | `routes.py:646`. |
| Mark / Update inner "title cannot be cleared" | merged into validator row | right (2) | `tasks/schemas.py` TaskUpdate validator; `tasks/public.py:626-627` twin. |

Result: 20 right, 1 REMOVED-BUT-REAL (filters).

## Step 2b: new row and statement types

| New type | Checked | C | W | U | V | Notes |
|---|---|---|---|---|---|---|
| Request-validator rows ("422: <validator text>") | 31 (create task 3, mark 6, update task 6, update goal 7, create goal 3, accept 6) | 29 | 0 | 0 | 2 | Status 422 right. V: UC-GOA-03 E2 says "due date" for `due_at`; UC-GOA-01 E6 garbled. Caveat for all: the envelope `message` is "Request validation failed"; validator text is only in `details[].msg` with "Value error, " prefix (`core/errors.py:299-330`). Merge note "also checked later at …" correct (UC-GOA-01 E3/E4). Mark-task rows reachable only by API (UI sends `{status, expected_revision}`, `task-list.tsx:349`). |
| "Consistency checks on stored data" rows | 11 in sample | 4 | 1 | 0 | 6 | C: mark C1, update C1, UC-GOA-11 C2, UC-GOA-09 C2. W: UC-GOA-10 C1 "Invalid task filters" (request check). V: GoalRead `references_fit_goal_bound` C1 on UC-GOA-06, -02, -01, -11, -09 (response projection, `goals/schemas.py:129-137`; never fires on stored data, and would be 500, not "Rejected with"); UC-GOA-01 C2 TaskCreate due_at (pre-empted request check, not stored data). Outside sample: UC-AUT-01/02/03 C1 C (sessions deleted on deletion, `deletion_routes.py:127-128`); UC-GOA-04 C1 C (TaskConflict→GoalConflict 409, `goals/public.py:794-835`). |
| "Pre-empted by E10" label | 1 | 0 | 0 | 0 | 1 | UC-GOA-01 E18 (step 1, R4). |
| Redirect row (Google callback) | 1 | 1 | 0 | 0 | 0 | Result right; When "the step fails (6 checks)" is vague text. E1 503 correctly listed as not redirected (`routes.py:1008-1011`). |
| "…; the system then <side effect>" Result | 1 | 1 | 0 | 0 | 0 | UC-AUT-04 E7. E8/E9 also record a failure (`_login_record`, `routes.py:208-227`) but lack the clause (missing, not wrong). |
| Field Limits tables | 33 (goal/task 20, auth 6, owner 5, `cap-0a5f…` 2) | 28 | 0 | 0 | 5 | V: `key`, `position` raw names; Task title listed twice; owner "next"; "Userinfo sub". |
| Enabled/Disabled cells with text | 3 | 0 | 0 | 0 | 3 | Content right but raw code: "Date-only deadline: `!!dueAt`" (`task-form.tsx:96`); account deletion `deletion.isPending` ×2 (`account-deletion.tsx:102-126`). Buttons still raw: Load current task `refreshing` (`task-form.tsx:148-149`), Change password `!ready \|\| change.isPending` (`change-password-dialog.tsx:71-73`). |
| State origins ("set to X in: <UC>", initial markers) | 11 | 11 | 0 | 0 | 0 | Owner 1, phase 1, status 5; `[*]` Task inbox, Goal active, Owner active, status queued, phase queued. |
| Client-side rule IDs on mock fields | 3 | 2 | 0 | 0 | 1 | BR-GEN-02, BR-GEN-18 C; BR-GEN-03 "must pass its custom check" V. |
| UI text bound to client function (Shown) | 6 UCs | 4 | 0 | 0 | 0 | Delete task, update task, accept, change password right. Update goal 409 Shown empty (should be `goal.conflictDraftRetained`, `goal-form.tsx:116, 371`); mark task Shown empty (UI shows `task.updateFailed` for every error, `task-list.tsx:228`) — 2 losses, not counted. |
| "(shown as "Goal revision counter…" on UC-…)" copied into other UCs' When cells | 6 | 0 | 6 | 0 | 0 | UC-GOA-05:71 E5, UC-GOA-03:75 E7, UC-GOA-07:82 E14, UC-GOA-08:82 E14, UC-GOA-01:80 E12, rules:60 BR-GOA-47. The quoted UI texts contradict the real ones on those screens. 5 counted as new W (UC-GOA-03 E7 is already W, below). |

Other new W (not a new type): N1 UC-GOA-03 E7 "goal revision exhausted" on create (reconcile writes nothing for a new task, so it cannot fire; and `GoalConflict` is not caught in `create_task`, `tasks/public.py:448-485`, so it would be 500); N2 TS-UC-GOA-03-08 tests it; N3/N4 accept lists BR-GOA-64 and BR-GOA-92 (TaskCreate messages pre-empted by proposal validators, `goals/schemas.py:181-207`); N5 TS-UC-GOA-01-10 tests the manifest >100 row (R3). With the five "(shown as …)" rows: **new W = 10**.

## Step 3: totals, slice15 vs slice16

Per page: all elements n: C/W/U/V | old element types n: C/W/U/V. Old types = all minus arrows/break arms, Shown cells, map edges, mock elements, ER, Field Limits and the new stored-data rows.

| Page (s16) | slice15 all | slice16 all | slice15 old | slice16 old |
|---|---|---|---|---|
| F: goal/task (merged; s15 = F tasks + F goals) | 198: 149/6/0/43 | 182: 124/1/0/57 | 76: 43/4/0/29 | 68: 35/1/0/32 |
| F: auth | 68: 53/1/0/14 | 57: 46/0/0/11 | 20: 15/0/0/5 | 14: 7/0/0/7 |
| R: goal/task (s15 = R tasks + R goals) | 85: 60/2/0/23 | 110: 78/2/0/30 | = all | = all |
| R: auth | 36: 23/0/0/13 | 30: 21/0/0/9 | = all | = all |
| Delete task UC-GOA-05 | 51: 40/1/0/10 | 48: 38/1/0/9 | 34: 27/0/0/7 | 32: 26/1/0/5 |
| Create task UC-GOA-03 | 48: 34/3/0/11 | 52: 39/4/0/9 | 35: 24/3/0/8 | 39: 29/4/0/6 |
| Mark task UC-GOA-07 | 61: 47/0/0/14 | 69: 57/1/0/11 | 48: 38/0/0/10 | 56: 48/1/0/7 |
| Update task UC-GOA-08 | 65: 53/0/0/12 | 72: 62/1/0/9 | 48: 39/0/0/9 | 56: 49/1/0/6 |
| Update goal UC-GOA-06 | 50: 34/5/0/11 | 57: 49/0/0/8 | 38: 26/3/0/9 | 46: 41/0/0/5 |
| Create goal UC-GOA-02 | 35: 27/0/0/8 | 40: 30/0/0/10 | 25: 19/0/0/6 | 30: 23/0/0/7 |
| Accept UC-GOA-01 | 75: 52/4/0/19 | 92: 65/5/0/22 | 59: 39/4/0/16 | 74: 50/5/0/19 |
| Change password UC-OWN-03 | 50: 41/0/0/9 | 52: 47/0/0/5 | 37: 30/0/0/7 | 38: 35/0/0/3 |
| Login UC-AUT-04 | 55: 40/4/0/11 | 52: 41/2/0/9 | 44: 32/4/0/8 | 41: 34/2/0/5 |
| Lifecycle Task | 13: 10/0/0/3 | 13: 10/0/0/3 | = all | = all |
| Lifecycle Goal | 7: 6/0/0/1 | 8: 7/0/0/1 | = all | = all |
| Tests (task-UC rows) | 114: 44/3/0/67 | 130: 61/3/0/66 | = all | = all |

| View | slice15 | slice16 |
|---|---|---|
| **All elements** | 1011: C 713 (70.5%) / W 29 (2.9%) / U 0 / V 269 (26.6%) | **1064: C 775 (72.8%) / W 20 (1.9%) / U 0 / V 269 (25.3%)** |
| All, without tests | 897: 669 (74.6%) / 26 (2.9%) / 0 / 202 (22.5%) | 934: 714 (76.4%) / 17 (1.8%) / 0 / 203 (21.7%) |
| **Old element types** | 719: C 475 (66.1%) / W 23 (3.2%) / U 0 / V 221 (30.7%) | **785: C 554 (70.6%) / W 20 (2.5%) / U 0 / V 211 (26.9%)** |
| Old types, without tests | 605: 431 (71.2%) / 20 (3.3%) / 0 / 154 (25.5%) | 655: 493 (75.3%) / 17 (2.6%) / 0 / 145 (22.1%) |

Note: all-element W and old-type W are both 20: every W sits in an old-type statement; the one stored-data W (item 38, filters) is counted in the old view because it replaces the old UC-TAS-06 exception row.

| Group | slice15 | slice16 |
|---|---|---|
| Exception rows | 91: 69/9/0/13 | 99: 86/7/0/6 |
| Shown cells | 15: 14/1/0/0 | 13: 13/0/0/0 |
| Arrows / break arms | 128: 94/4/0/30 | 129: 88/0/0/41 |
| Mock elements | 43: 42/0/0/1 | 33: 31/0/0/2 |
| Mock rules | 13: 4/0/0/9 | 14: 6/0/0/8 |
| ER relations | 2: 2/0/0/0 | 2: 2/0/0/0 |
| Feature-map edges | — (1 W) | 31: 27/0/0/4 |
| New: stored-data rows | — | 11: 4/1/0/6 |
| New: Field Limits (sample pages) | — | 26: 23/0/0/3 |
| New: validator rows | — | 31: 29/0/0/2 |

Mock notes: the task form mock names a button "Update a task", not a real label (real `saveTask`/`createTask`, `task-form.tsx:321-323`); "Keep my draft … {revision}" keeps a placeholder; the goal form mock is gone (loss of 1 mock).

## Step 4: lifecycle pages (every sentence and edge)

| Lifecycle | slice16 n: C/W/U/V | Findings |
|---|---|---|
| Task | 13: 10/0/0/3 | Unchanged template. V: "A screen may offer fewer values", "Restrictions are listed…", progress hedge. C: "Mark task state sends: done, todo" (`task-list.tsx:349`); initial `[*] --> inbox`. |
| Goal | 8: 7/0/0/1 | V: BR-GOA-106 (progress) listed under state-dependent rules. No change-of-state section (none in code beyond create/delete). |
| Owner | 10: 9/0/0/1 | L1 fixed. V: BR-GEN-64 raw datetime. Missing edge active → disabled (deletion request disables the owner, `deletion_routes.py:117-130`): loss, not counted W. |
| Deletion phase | 6: 4/1/0/1 | W: state list only `complete` (L2). Diagram `[*] --> queued` plus an isolated `complete`; real chain queued → auxiliary → remote → graph → storage → shared → database → references → verify → complete (`deletion_cleanup.py:201-238`). V: hedge "order not determined from the code". |
| Deletion status | 17: 17/0/0/0 | All five transitions right: `[*]→queued`, queued→running, failed→running, running→succeeded, queued/running→failed (`deletion_worker.py:53, 84-96, 132-136`); state set matches the CHECK constraint (`deletion_models.py:18-20`). |

## Step 5: presentation defects (page:line)

| Defect | Where |
|---|---|
| Same "(shown as …)" note repeated up to 4× in one cell | UC-GOA-01:80, UC-GOA-03:75, UC-GOA-05:71, UC-GOA-07:82, UC-GOA-08:82, `fn-rules--cap-3f0d8680:60` |
| Raw identifiers / placeholders | UC-GOA-05:58 "stale_revision state"; F goal/task:345 "expectedrevision", :350 "key", :353 "position … &lt;"; F owner `cap-9056fbe1`:46 "next"; F goal/task:68, :320 "Mark {title} {state}", :292 "{revision}"; `{expected_revision}`/`{task.revision}` in Results; rules:17 BR-GOA-04 "DueInstantOffsetRequired"; UC-GOO-01:11, 49, 62 `SESSION_COOKIE` as an entity; raw endpoint titles UC-AUT-04, UC-AUT-02 |
| Duplicates | F goal/task:361-362 Field Limits Task title twice; F goal/task:16 Task entity node `e3` twice; rules duplicates BR-GOA-06/13/18/28-30, BR-AUT-03/06 |
| Combined entity label "AuthSession , Owner" | UC-OWN-03:19, UC-ACC-01:18, UC-GOO-01:17, UC-GOO-02:17, `cap-9056fbe1` map |
| Empty cells | tests:37 TS-UC-GOA-06-10; `fn-tests--cap-b5c9…`:16 TS-UC-ACC-02-02, :37, :46, :47 (ACC-01-02/-11/-12); F goal/task UC table Goal cells :65, :73-75; Shown empty on update-goal 409 and all mark-task rows |
| Punctuation | ".;" tests:11, 20, 21 |
| Unreadable sentences | UC-AUT-04:48 "verifies cookie, submitted."; UC-GOO-01:45-46 "verifies userinfo" ×2; UC-GOO-01:56 "the step fails (6 checks)"; UC-GOO-01:49 "may delete/update Account Owner, SESSION_COOKIE"; UC-GOA-01:74 E6; rules:113 BR-GOA-100 "Task can change from any state to datetime.now(UTC)." (kept V as in recheck; arguably W) |
| Truncated label | F goal/task:21 "Action refresh current go…" |
| Generic actor | "Who Uses It: Signed-in user / User" on every feature page |
| Mermaid / tables | No parse risk found (`%% {` comment harmless); column counts consistent (scripted check). |

## Remaining W (20) by cause

| # | Cause | W | Items | General static rule could fix? |
|---|---|---|---|---|
| 1 | Shared reconcile helper's conditional write / guard attributed to the create path | 5 | 5, 7, 10, N1, N2 | Yes: drop effects whose change test compares IDs generated in the same call or fields the path never sets. |
| 2 | Per-UC "(shown as …)" annotation copied into other UCs' rows | 5 | N6-N10 | Yes: Shown text only from the UC's own client call; never copy into When/BR text. |
| 3 | Inner / remapped message instead of what the user gets | 6 | 23, N3, N4, 30, 34, 61 | Yes: extend twin-merge to BR lists; apply in-handler catch-and-reraise (409→503); "exception class not mapped by this router ⇒ 500". |
| 4 | Schema bound of a stored list not propagated | 2 | R3, N5 | Partly: needs provenance (manifest built from `PlanProposal.tasks ≤ 100`). |
| 5 | Request-derived check filed as stored-data check | 1 | 38 | Yes: classify by data origin (route query/body ⇒ request). |
| 6 | "or repeat" claim after de-duplication | 1 | 50 | Yes: detect `set()` / `dict.fromkeys` before the check. |
| — | Lifecycle phase list (outside the 20) | 1 | L2 | Yes: collect every literal assigned to `phase`. |

Counts are by hand (≈ ±5%). W count 20 = 10 carried (5, 7, 10, 23, 30, 34, 38, 50, 61, R3) + 10 new.

## What could not be checked

- Rendered UI and runtime behaviour (static reading only); citations in the pages were not re-checked.
- Merged F/R pages make per-page slice15/slice16 comparison approximate; tests compared on the task-UC subset only.
- BR-GOA-100 and accept E19/E20 keep their recheck classes.
