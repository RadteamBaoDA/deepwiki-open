# Accuracy audit, round 2: Umwelt-OS slice wiki (functional pages)

## Scope

- **Source checked:** `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c`. Every `file:line` below is repository-relative at that commit.
- **Pages:** the `fn-*.md` files in `slice5-functional_pages/` (17 audited). Round one audited `slice3-functional_pages/`; see `accuracy-audit-slice.md`.
- **Method:** the same as round one.
  - Every factual statement is counted, except headings, Confidence lines and notes, and the Traceability tables.
  - Classes: **C** correct, **W** wrong, **U** unsupported, **V** vague.
  - Citations: **OK**, **NEAR**, **WRONG**, **NONE**.
  - A negative claim is W when the code has the thing.
  - Test rows count as two statements (the scenario or expected text, and the coverage claim).
  - Rule-page "Inconsistency" flags count as their own statement, with citation NONE.
- **Two applied conventions, used the same way on every page:**
  - Internal caller-contract guards (`ValueError`/`RuntimeError` a user can never trigger) are V.
  - A check listed under a use case whose code path never runs it, or can never trigger it there, is W.

### Sample, and how it maps to round one

Pages are identified by their first heading. Use-case IDs were renumbered between rounds.

| Round-one page | Round-two page (file) |
|---|---|
| F: Owner task management (`cap-38ee0e6f`) | F: Owner task management (`fn-feature--cap-81273fd8.md`) |
| F: Strategic goal management (`cap-78d6abac`) | F: Goal and Task Management (`fn-feature--cap-3f0d8680.md`). Goals are now in a merged capability. |
| F: Account authentication and session management | same (`fn-feature--cap-fc749882.md`) |
| R: Owner task management | same (`fn-rules--cap-81273fd8.md`) |
| R: goals (did not exist) | R: Goal and Task Management (`fn-rules--cap-3f0d8680.md`) |
| R: Account auth and session | same (`fn-rules--cap-fc749882.md`) |
| UC-TAS-02 Delete task | UC-TAS-03 Delete task |
| UC-TAS-01 Submit task form | UC-TAS-02 Create task |
| UC-TAS-03 Mark task state | UC-TAS-04 Update task |
| UC-GOA-04 Edit goal | UC-GOA-03 Update goal |
| UC-GOA-02 Create strategic goal | UC-GOA-01 Create goal |
| UC-GOA-01 Accept proposed goal plan | UC-TAS-01 Accept plan proposal into goal tasks |
| UC-AUT-09 Change account password | UC-AUT-09 Change account password |
| UC-AUT-04 Log in account owner | UC-AUT-04 Authenticate account owner with password |
| Lifecycle: Task (`fn-lifecycle--Task.md`) | same file |
| Lifecycle: Goal | same file, byte-identical to round one |
| Test scenarios: Owner task management | same (`fn-tests--cap-81273fd8.md`) |

Two other Task lifecycle files also exist, with the same heading "Lifecycle: Task". Both existed in round one too. They are not counted, see A5.
- `fn-lifecycle--Task-status.md` is unchanged.
- `fn-lifecycle--Task-deleted_at.md` has only reworded text.

## C. Totals

### Per page, round 1 vs round 2

| Page | R1 Stmts | R1 C / W / U / V | R2 Stmts | R2 C / W / U / V | R2 Cite OK / NEAR / WRONG / NONE |
|---|---|---|---|---|---|
| F: tasks | 36 | 24 / 4 / 0 / 8 | 48 | 28 / 5 / 0 / 15 | 33 / 5 / 7 / 3 |
| F: goals | 24 | 16 / 2 / 1 / 5 | 49 | 27 / 6 / 0 / 16 | 30 / 6 / 8 / 5 |
| F: auth | 26 | 16 / 6 / 0 / 4 | 25 | 19 / 4 / 0 / 2 | 19 / 2 / 3 / 1 |
| R: tasks | 10 | 10 / 0 / 0 / 0 | 31 | 21 / 3 / 0 / 7 | 30 / 1 / 0 / 0 |
| R: goals | — | page did not exist | 46 | 26 / 8 / 0 / 12 | 36 / 3 / 3 / 4 |
| R: auth | 24 | 13 / 5 / 0 / 6 | 55 | 26 / 7 / 0 / 22 | 52 / 1 / 0 / 2 |
| Delete task | 16 | 9 / 2 / 0 / 5 | 31 | 20 / 3 / 0 / 8 | 22 / 4 / 5 / 0 |
| Create task | 14 | 5 / 4 / 0 / 5 | 46 | 20 / 16 / 0 / 10 | 35 / 1 / 10 / 0 |
| Mark / update task | 14 | 4 / 3 / 0 / 7 | 22 | 14 / 3 / 0 / 5 | 16 / 0 / 6 / 0 |
| Edit goal | 9 | 4 / 4 / 0 / 1 | 39 | 28 / 4 / 0 / 7 | 34 / 2 / 3 / 0 |
| Create goal | 9 | 2 / 5 / 0 / 2 | 24 | 18 / 3 / 0 / 3 | 15 / 7 / 2 / 0 |
| Accept plan | 9 | 3 / 4 / 1 / 1 | 56 | 38 / 3 / 0 / 15 | 46 / 6 / 4 / 0 |
| Change password | 32 | 22 / 6 / 0 / 4 | 31 | 22 / 1 / 0 / 8 | 28 / 3 / 0 / 0 |
| Login | 39 | 27 / 7 / 0 / 5 | 38 | 25 / 7 / 0 / 6 | 35 / 0 / 3 / 0 |
| Lifecycle: Task | 8 | 0 / 7 / 0 / 1 | 3 | 1 / 1 / 0 / 1 | 0 / 1 / 0 / 2 |
| Lifecycle: Goal | 3 | 1 / 1 / 0 / 1 | 3 | 1 / 1 / 0 / 1 | 1 / 0 / 0 / 2 |
| Tests: tasks | 26 | 11 / 2 / 0 / 13 | 86 | 56 / 12 / 0 / 18 | 0 / 43 / 0 / 43 |
| **Total** | **299** | **167 / 62 / 2 / 68** | **633** | **390 / 87 / 0 / 156** | **432 / 85 / 54 / 62** |

### Overall, side by side

| | Stmts | % correct | % wrong | % unsupported | % vague | Cite OK | NEAR | WRONG | NONE |
|---|---|---|---|---|---|---|---|---|---|
| Round 1 (16 pages) | 299 | 55.9% | 20.7% | 0.7% | 22.7% | 56.2% | 15.1% | 21.1% | 7.7% |
| Round 2 (17 pages) | 633 | 61.6% | 13.7% | 0.0% | 24.6% | 68.2% | 13.4% | 8.5% | 9.8% |
| Round 2 without the new goal-rules page | 587 | 62.0% | 13.5% | 0.0% | 24.5% | — | — | — | — |
| Round 1 without the test page | 273 | 57.1% | 22.0% | 0.7% | 20.1% | — | — | — | — |
| Round 2 without the test page | 547 | 61.1% | 13.7% | 0.0% | 25.2% | — | — | — | — |

**Raw counts, round 2:**
- Statements: C 390, W 87, U 0, V 156.
- Citations: OK 432, NEAR 85, WRONG 54, NONE 62.

**Reading the numbers:**
- **Volume.** The generator now writes 2.1x as many statements. The wrong *rate* fell from 21% to 14%, but the absolute number of wrong statements rose from 62 to 87, and vague statements more than doubled (68 to 156).
- **Citations.** This is the clearest improvement: CITE_WRONG fell from 21% to 8.5%. The use-case rules and exception lines now cite the real check lines. Summary bullets, triggers and screens still cite the `api.ts` wrapper.
- **What improved.** The "No precondition / No exception / No change to data / None found" negatives are gone from every sampled use case. That was the largest error class in round one. Goal use cases went from templates to real check lists.
- **What got worse.**
  - **Misattribution.** Rules from one endpoint now appear under another, and Create task is the worst case (W 16 of 46).
  - **Rule-page bloat.** The rules pages are now dominated by duplicates, "could not be worded" rules, internal invariants and other endpoints' rules: V is 40% on the auth rules page, and 12 of 46 statements are V on the goal rules page.
  - **Auth.** Every round-one auth error is still present, and the login password error has spread to two more places.

## D. Status of round-one items

Only the functional items are covered. Error #10 and gap #10 (developer pages) are out of scope.

### Errors

| # | Round-one error | Status | Evidence (round-two page and statement; code) |
|---|---|---|---|
| E1 | Task lifecycle: "No change into or out of …" x6, empty diagram | **STILL THERE (milder)** | `fn-lifecycle--Task.md` dropped the six false sentences, but the diagram is still empty. No sampled page states a status transition, the default, or done <-> `completed_at`. `-Task-status.md` shows only `[*] --> inbox`, and `-Task-deleted_at.md` says "Deletion is the only task state change". Code: `modules/tasks/schemas.py:20, 50`, `apps/web/src/modules/tasks/task-list.tsx:349`, `modules/tasks/public.py:515-522`, `modules/tasks/models.py:48` |
| E2 | Accept plan: "No precondition / No exception / No change / None found"; "AI-proposed" | **FIXED** | UC-TAS-01 lists inactive goal, stale and exhausted revision, idempotency reuse, the 1000-manifest cap, `task_index`, milestone-ID conflict and entity bounds. Verified at `modules/goals/public.py:867-872, 905-938, 1016-1033, 1073-1074`. The postcondition is now positive and "AI-proposed" is gone. Left over: the goal statement "The system creates Task" (V), and replay, confirm dialog and receipt are not described. |
| E3 | UC-TAS postconditions "No change to data or messages" | **PARTLY** | Delete is fixed ("marked deleted, UTC time, revision +1"; `public.py:831-832`). Create's postcondition "goal updated" is W: reconciling a new task normally writes nothing (`modules/goals/public.py:519-528`; milestone links must name existing tasks, `modules/tasks/public.py:960-965`). Update (UC-TAS-04) has no postcondition and no write step (`public.py:603-655`). |
| E4 | "mark a task's title and current state from the task list" | **NEW FORM** | The feature sentence is gone. UC-TAS-04 Goal now says "change an existing task's details from the task list", and Trigger and step 1 are still the raw template "Mark {title} {state}". The list only toggles `done`/`todo` (`task-list.tsx:348-349`, `taskGoal.json:79`). Details are edited in `task-detail.tsx:357-372` / `task-form.tsx:212-213`. |
| E5 | Goal create/edit "None found" / "No exception"; trigger not found | **FIXED, with a new error in its place** | UC-GOA-01 has the "Create goal" trigger (`apps/web/src/modules/goals/goal-form.tsx:320`) and 4 exceptions. UC-GOA-03 has 12 exceptions and 15 rules. New: "milestones must be at most 100 characters" (N3 below). Description/outcome ≤ 10000 is still absent (`modules/goals/schemas.py:34-35`). |
| E6 | Login "Password must contain 12 to 128 characters" | **STILL THERE, spread** | Still at UC-AUT-04 E7. It now also appears on the feature page ("passwords must be between 12 and 128 characters") and in UC-AUT-04 step 2 ("at least 12"). Login accepts 1-128 (`core/auth/schemas.py:62`); 12 comes from `SetupRequest` (`core/auth/schemas.py:35`) and 12-128 from `core/auth/recovery.py:30-31`. |
| E7 | "Invalid email identifier" shown on login / change password | **STILL THERE** | UC-AUT-04 E4 and UC-AUT-09 E3. Login returns 401 "Email or password is incorrect" (`core/auth/routes.py:360-364`). Change password takes no email; a bad stored email gives 401 "Authentication required" (`core/auth/public.py:83-88`). |
| E8 | "Sign-in fails with '_PASSWORD_INCORRECT'" | **STILL THERE** | Renumbered to BR-AUT-42. It is reauthentication, and the user sees "Password is incorrect" (`core/auth/routes.py:630-645, 68`). |
| E9 | Backoff: "remaining attempt count", "no calculation", backoff on the success path | **STILL THERE** | BR-AUT-30, BR-AUT-53 ("No business calculation is defined", while the cited line holds `min(2**(failures-3), 900)`) and UC-AUT-04 step 9 (on the success path). A correct E3 was added, so the page now contradicts itself. Code: `core/auth/routes.py:193-205, 216-227`. |
| r-u | BR-AUT-01 "Inconsistency" flag | **STILL THERE (moved)** | Now on BR-AUT-06. The back end also requires ≥ 12 (`core/auth/schemas.py:100`). |
| r-u | "External clients can end a user's other sessions" | **FIXED in prose** | The UC table still gives the actor "External client" for AUT-02/03/06, which are driven by `apps/web/src/modules/account/google-link.tsx:113-133`. |

### Gaps

| # | Round-one gap | Status | Evidence |
|---|---|---|---|
| G1 | No goal rules page; no goal validation or state rule | **PARTLY** | `fn-rules--cap-3f0d8680.md` now exists with 42 rules. However: 12 are export, erasure or invariant noise, 8 are task rules, 4 flags are wrong, and BR-GOA-03 is wrong. Not on it: goal statuses, description/outcome ≤ 10000, the `manual_progress` rules, the accept-plan rules (`modules/goals/schemas.py:12, 34-35, 88-89`; `modules/goals/public.py:1016-1033`). |
| G2 | No Edit task use case | **PARTLY** | UC-TAS-04 "Update task" exists but is traced to the list toggle. The detail Edit -> TaskForm -> `updateTask` path is absent (`task-detail.tsx:357-372`, `task-form.tsx:212-213`). |
| G3 | Task field validation | **PARTLY** | Now listed under Create: title, description, due XOR, offset, ≤ 100 unique entities, canonical entities, active goal. Still absent: title/status not clearable (`modules/tasks/schemas.py:72-75`), `completed_at` only for done (`public.py:628-629`), max 2 goals (`modules/goals/public.py:432-433`). The task title is mislabelled "Milestone title" (N13). |
| G4 | Conflict handling (codes, `current_revision`, UI keeps draft) | **PARTLY** | The codes `stale_revision` and `revision_exhausted` now appear (BR-TAS-24/25, Delete E6/E7, BR-GOA-14/15/29, UC-GOA-03 E3/E4). Still absent: HTTP 409 with `current_revision` (`modules/tasks/routes.py:48-55`, `modules/goals/routes.py:47-54`), "Task link changed during update" (`modules/tasks/public.py:553-554`), and every UI recovery path (`task-form.tsx:117-176`, `task-detail.tsx:158-200`, `task-list.tsx:226-246, 357-366`, `goal-form.tsx:95-131, 425-429`). The goal "Load current goal" button appears only as the garbled UC-GOA-05 "View/Search Goal". |
| G5 | Permissions | **STILL THERE** | No sampled page mentions any of the following. Tasks: workspace write (`modules/tasks/routes.py:30-36`), admin viewer read-only (`task-list.tsx:184`, `task-detail.tsx:378, 405`), member 403 (`tests/unit/modules/tasks/test_scope.py:37-49`). Goals: workspace write (`modules/goals/routes.py:35, 90, 127, 149, 171`), admin viewer read-only (`modules/goals/public.py:98, 110`). Module gate (`modules/goals/routes.py:29`). |
| G6 | Task state rules and side effects | **PARTLY** | Fixed: tombstone, `deleted_at` and revision +1 on delete; active-goal link on create. Still missing: done <-> `completed_at` (`public.py:438, 515-522`), revision +1 on update (`:639`), goal reconcile on update and delete (`:641-655, 833-846`). The reconcile is now attributed to Create, where it is normally a no-op (N4). |
| G7 | Goal lifecycle, auto/manual progress, hard delete detaching tasks, milestone toggle | **PARTLY (mostly still there)** | Now present: only active goals accept plans (BR-TAS-30), and the progress formula. Still absent: the statuses active/completed/paused/cancelled (`modules/goals/schemas.py:12`); `fn-lifecycle--Goal.md` is byte-identical to round one. Also absent: manual mode (`modules/goals/public.py:710-714`, `goal-form.tsx:212-228`), delete detaching tasks (`modules/tasks/public.py:968-994`), and the milestone toggle (`goal-detail.tsx:60-72, 305-307`). |
| G8 | Change password content | **PARTLY (mostly still there)** | Still missing: the current-password check, 403 "Password is incorrect" / UI "The current password is incorrect." (`core/auth/routes.py:670-671`, `change-password-dialog.tsx:52`, `account.json:30`), max 128, and the 429 message. The confirmation match appears only as the raw key "Password.mismatch". Session rotation is described only as "creating or deleting Login Session records" (`routes.py:676-690`). The screen and trigger are now correct. |
| G9 | Login content | **PARTLY (mostly still there)** | Still missing: Origin 403 (`routes.py:311-312`), the per-minute window (`:154`), counters cleared on success (`:218-220`), omitted identifier = account 1 (`:352-358`), 503 "Sign-in is temporarily busy" (`:375-385`), session lifetime (`:411`). The backoff formula appears, but on the success path. |

## E. New errors since round one (most damaging first)

These statements were not wrong in round one, either because they did not exist or because the page said nothing.

| # | Page and statement | What the code says | Evidence |
|---|---|---|---|
| N1 | **UC-TAS-02 Create task.** Steps 4-5 "Check whether the requested task cannot be found" / "…conflicts with the current state of the record". Exceptions E7-E11 (materialization idempotency scope, server-generated ID occupied, > 2 goals, > 100 linked task IDs, goal revision exhausted). Rules BR-GEN-11/40 and BR-GOA-18/22. All repeated as TS-UC-TAS-02-08 to -12. | `create_task` never raises `TaskMissing`, has no revision and passes no idempotency key. The idempotency and ID-conflict checks run only when accepting a plan. The reconcile bounds cannot be hit by one create. | `modules/tasks/public.py:448-484` (create), `:410-426` (idempotency branch, accept-plan only, called from `modules/goals/public.py:965-979`), `:459-461` (one goal) |
| N2 | **F: auth line 5** "Sign-in with a password … passwords must be between 12 and 128 characters". **UC-AUT-04 step 2** "Password must be at least 12 characters long", which contradicts step 3 on the same page. | Login accepts 1-128. 12 is first-run setup; 12-128 is recovery / invitation staging. | `core/auth/schemas.py:62` vs `:35`, `core/auth/recovery.py:30-31` |
| N3 | **F: goals line 5** "Milestone titles are limited to 100 characters". **BR-GOA-03** "Milestones must be at most 100 characters long". **UC-GOA-01 step 3** (and its BR-GOA-03). | 100 is the milestone *count*; the title limit is 500. This also contradicts BR-GOA-01 on the same page. | `modules/goals/schemas.py:21` (title ≤ 500), `:40, :74`, `modules/goals/models.py:58` (≤ 100 milestones) |
| N4 | **UC-TAS-02** "Side effects: Goal", step 8 "Update the goal record with the recalculated progress and milestones", and the postcondition "goal updated". Meanwhile Update and Delete, where the linked goal really changes, say nothing. | A new task cannot yet be linked by a milestone, so reconcile normally finds nothing to change. It writes only if the stored progress had drifted. Update and delete do reconcile. | `modules/tasks/public.py:960-965`, `modules/goals/public.py:519-528`; `modules/tasks/public.py:641-655, 833-846` |
| N5 | **F: goals line 5** "Any request is also rejected if a linked task has reached its maximum revision". | Only goal deletion does this, when it detaches linked tasks. | `modules/tasks/public.py:990-991`, called only from `modules/goals/public.py:824` |
| N6 | **UC-AUT-04 step 6** "Login attempts checked … across all addresses". | Login is explicitly exempt from the global cap. | `core/auth/routes.py:148-153, 168` |
| N7 | **BR-AUT-26** "Sign-in is rejected with 'Invalid verified Google identity'". **BR-AUT-48** "Sign-in is rejected when the identity does not belong to the workspace owner". | BR-AUT-26 is invited-account provisioning. BR-AUT-48 is the Google link branch (existing link must match issuer and subject). Neither is sign-in. | `core/auth/public.py:352-383`; `core/auth/routes.py:925-979` vs login branch `:886-922` |
| N8 | **BR-GEN-39** (UC-TAS-02 Create task, UC-TAS-01 Accept plan) "rejected … when the goal is missing for an active account". | Inverted: the *goal* must be active and owned. A missing or foreign goal is stopped earlier with "Goal link is missing or foreign". | `modules/goals/public.py:405-421, 449-450` |
| N9 | **BR-AUT-15** "rejected … when there is no acting user". | Inverted: with no actor the function returns None and rejects nothing. The 401s are for a missing, foreign or expired session or an inactive account. | `core/auth/public.py:326-348` |
| N10 | **BR-GOA-21, UC-GOA-03 E7** "rejected when … any milestone task is linked more than once". | Several milestones may link one task; IDs are de-duplicated before validation (the docstring says so). | `modules/goals/public.py:603-614` |
| N11 | **UC-TAS-03 E4 and BR-TAS-12** "If no goal is specified and no live task matches…". **BR-TAS-18** "A request without a locator is rejected when no matching session is found". | Both are plain "task not live in this workspace -> 404 Task not found". `goal_id` is the stored link, not a request field, and no session is involved. | `modules/tasks/public.py:788-802, 530-544` |
| N12 | **Task rules or export checks presented as goal rules.** BR-GOA-36 "clear a task's status" under Update goal. BR-GOA-23 "a goal's next due date and next due time". BR-GOA-30 "goal operation rejected with record_changed". False "Inconsistency" flags on BR-GOA-01/02/04, where API, DB and UI agree. | Due date/time and the status rule are task rules. `record_changed` is task-export validation (returns `valid=False`). The limits agree in all three layers. | `modules/tasks/schemas.py:74-75`, `modules/tasks/public.py:613-614, 253-255`, `modules/goals/schemas.py:21, 36, 37, 40`, `modules/goals/models.py:47, 58`, `goal-form.tsx:85, 87, 221-222` |
| N13 | **BR-GEN-25/26** under Create task and Update task: "Milestone title must be 1-500". | It is the task title. The citation is the goal title; the milestone title is a third place. | `modules/tasks/schemas.py:18, 49`; cited `modules/goals/schemas.py:33`; milestone at `:21` |
| N14 | **BR-GOA-40** "The item is marked as complete", attached to the progress formula 6 times (goal rules page, goal feature page x2, UC-GOA-01, UC-GOA-03, UC-TAS-01). | The code computes a progress percentage; it marks nothing complete. | `modules/goals/public.py:296-302` |
| N15 | **Wrong user-visible messages:**<br>- UC-TAS-03 E6 "the system shows 'stale_revision'".<br>- F: tasks line 43 and BR-TAS-28: an instant filter without an offset shows "instant filters must include a timezone offset".<br>- UC-TAS-01 A14: rejected with "due_date and due_at are mutually exclusive".<br>- F: tasks line 5: owners can "search" their tasks from the task screens. | - The delete conflict shows "Task revision is stale; no deletion was replayed." (API message "Expected revision N but task is at M").<br>- The route replaces the filter error with "Invalid task filters".<br>- On the proposal path the message is "proposal due_date and due_at are mutually exclusive".<br>- The web UI never sends `q`. | `apps/web/locales/en-us/taskGoal.json:17`, `modules/tasks/public.py:817-822`; `modules/tasks/routes.py:84-107`; `modules/goals/schemas.py:194-195`; `task-list.tsx:302`, `tasks-gadget.tsx:38` |

Misattributions classed C because the rule text is true:
- UC-AUT-04 BR-GEN-15 puts the reauth / delete-account "Current password 1-128" rule under login (`core/auth/google_schemas.py:27`).
- UC-AUT-09 BR-GEN-01 puts an email rule under change password, which has no email input.
- BR-GOA-14 cites the delete-goal check as a "goal update" rule (`modules/goals/public.py:809-814`).

## F. MISSING (by feature, ranked)

### Tasks

1. **Permissions.**
   - Writes need workspace write; a member without a share gets 403; the module can be switched off (`modules/tasks/routes.py:30-36`, `modules/tasks/public.py:91-114`, `tests/unit/modules/tasks/test_scope.py:37-49`).
   - Admin viewers are read-only: the checkbox, Edit and Delete are disabled or hidden (`task-list.tsx:184`, `task-detail.tsx:326, 378, 405`).
2. **Status rules.**
   - done sets `completed_at` and any other status clears it, on create and update (`modules/tasks/public.py:438, 515-522`); the DB invariant enforces the pair (`modules/tasks/models.py:48`).
   - An explicit `completed_at` is allowed only for done (`public.py:628-629`).
   - Title and status cannot be cleared (`schemas.py:72-75`).
   - The list toggle sets `done` or `todo` (`task-list.tsx:349`).
   - Default status: API `inbox` vs form `todo` (`schemas.py:20` vs `task-form.tsx:248`).
   - The lifecycle pages still show none of this.
3. **Edit-task form path:** detail Edit -> TaskForm -> PATCH with `expected_revision`, then cache invalidation (`task-detail.tsx:357-372`, `task-form.tsx:184-226`).
4. **Update and delete effects.**
   - Revision +1.
   - Goal reconcile on update: the linked milestone is completed or uncompleted, progress is recomputed unless manual, and both the old and new goal are reconciled on a move (`public.py:582-655`, `modules/goals/public.py:486-537`).
   - Goal reconcile on delete (`public.py:833-846`).
5. **Conflict recovery.**
   - `current_revision` in the 409 (`routes.py:48-55`).
   - Draft retained, load current, use current revision (`task-form.tsx:117-176`, `taskGoal.json:16`).
   - Delete retry with the current revision (`task-detail.tsx:158-200`).
   - List "Review current task" (`task-list.tsx:357-366`).
6. **Delete confirm dialog** bound to id + revision, with "Linked goal progress will be refreshed"; closes and invalidates on success (`task-detail.tsx:209-295`, `taskGoal.json:112-113`).
7. **List views** inbox/today/upcoming/blocked/completed/all (`public.py:687-773`, `schemas.py:158`, `task-list.tsx:93, 302`).
   - Local-day boundaries; today and upcoming exclude done and cancelled.
   - Default timezone Asia/Ho_Chi_Minh.
   - Newest first, keyset cursor.
   - UC-TAS-05 "View/Search Task" is traced to the 409 "Review current task" button instead.
8. **Goal-link limits:** the goal must be active and in the same workspace; at most 2 goals per mutation (`modules/goals/public.py:405-450`).
9. **Agent tools** `tasks.list/create/update/complete/delete` with approval (`modules/tasks/tools.py:135-165`, `modules/tasks/descriptor.py:27-33`).
10. **Rules page imbalance:** 11 of 31 rules are accept-plan rules and 7 are duplicates or V. The only create or update payload rule is BR-TAS-21.

### Goals

1. **Statuses and lifecycle.**
   - Statuses active/completed/paused/cancelled; default active; changed in the edit form (`modules/goals/schemas.py:12, 39, 73`, `goal-form.tsx:198-210`).
   - Only active goals accept plans or task links (`modules/goals/public.py:412-421, 1016-1019`).
   - The lifecycle page is still only `[*] --> active`.
2. **Permissions.**
   - Workspace write is needed for create, update, delete and accept (`modules/goals/routes.py:35, 90, 127, 149, 171`).
   - Admin viewers are read-only (`modules/goals/public.py:98, 110`).
   - Module gate (`modules/goals/routes.py:29`).
   - Edit/Delete are disabled until the owner read is verified (`goal-detail.tsx:339, 467-468`).
3. **Conflict UX.**
   - The 409 carries `current_revision` (`modules/goals/routes.py:47-54`).
   - The form keeps the draft and offers "Load current goal" (`goal-form.tsx:95-131, 371, 425-429`, `taskGoal.json:34`).
   - The delete dialog is frozen to id + revision (`goal-detail.tsx:87-146`).
   - Proposal conflicts have their own handling (`proposal-review.tsx:98-139`).
4. **Delete goal effects:** the goal row is hard-deleted (`modules/goals/public.py:829`), and linked tasks are detached with revision +1 (`modules/tasks/public.py:975-994`).
5. **Manual vs automatic progress** (`goal-form.tsx:212-228`; `modules/goals/public.py:473-483, 631-633, 710-714`; `modules/goals/schemas.py:88-89`).
   - The progress input is shown only in manual mode.
   - Task-linked milestones follow their task's done state.
   - `manual_progress` cannot be cleared.
6. **Field and list rules** (`modules/goals/schemas.py:33-35, 57-58, 90-91`; `modules/goals/routes.py:62-83`; `modules/goals/public.py:756-791`).
   - Title 1-500; description and outcome ≤ 10000; unique `entity_ids`.
   - List: status filter, search, newest first.
7. **Milestone completion toggle** on goal detail; task-linked milestones are read-only (`goal-detail.tsx:50-72, 305-307`).
8. **Accept plan.**
   - Idempotent replay returns `already_accepted`, checked before the active and revision checks (`modules/goals/public.py:1053-1065`).
   - Confirm dialog (`taskGoal.json:152`) and receipt (`proposal-review.tsx:80-93`).
   - Proposal bounds (`modules/goals/schemas.py:200-207`); proposal tasks default to `todo` (`:148`).
   - A new milestone starts completed only if its task is done (`modules/goals/public.py:995-999`).
9. **Revision +1 on every goal write** (`modules/goals/public.py:537, 715, 1092`).

### Auth

1. **Change password, current password verified:** 403 "Password is incorrect"; the UI shows "The current password is incorrect." (`core/auth/routes.py:670-671`, `change-password-dialog.tsx:52`, `account.json:30`).
2. **Change password, effects:** the new hash is stored; **every** session of the account is deleted, then a fresh session and CSRF token are issued; the UI shows "Password changed. Other sessions were signed out." (`routes.py:676-690`, `change-password-dialog.tsx:44-46`, `account.json:29`).
3. **Login, Origin and CSRF:** a disallowed Origin gives 403 "Origin is not allowed"; a missing CSRF token (from `GET /csrf`) gives 403 "CSRF token is invalid". Both are checked before any counter moves (`routes.py:311-316`).
4. **Login backoff, stated correctly** (`routes.py:154, 168-173, 176-231, 323-330`).
   - Per account + IP bucket: 3 free failures, then 2^(n-3) s, capped at 900 s; 1 h failure window.
   - Only 401s count, and success clears the counters.
   - Separately, 5 attempts per IP per minute, with Retry-After.
5. **Omitted login identifier** signs in bootstrap account 1 (`routes.py:352-358`).
6. **Login 503s:**
   - "Sign-in is temporarily busy; retry shortly" when the owner row is locked; this is not counted as a failure (`routes.py:375-385`).
   - Fail-closed "Authentication is temporarily unavailable" on a Redis outage (`routes.py:163-166`).
7. **Session lifetime:** 24 h, plus an 8 h idle timeout (`core/config.py:203, 216`, `routes.py:411`).
8. **Change-password UI rules** (`change-password-dialog.tsx:49-51, 71-73, 147`; `schemas.py:99-100`).
   - Button disabled until: current password filled, new ≥ 12, confirmation equal.
   - Max 128.
   - 429 shows "Too many attempts. Wait a minute and try again."
9. **Session details.**
   - The session list shows the 100 newest unexpired sessions (`routes.py:1208-1234`).
   - `GET /session` rotates CSRF when stale and returns `isInstanceAdmin` (`routes.py:1153-1183`).
   - Unlinking Google also needs reauth within 5 min (`routes.py:1142`).
   - Google state TTL is 300 s (`routes.py:756-774`).
10. **Fragmentation:** auth is still split over three overlapping capability pages (`cap-9056fbe1`, `cap-e4115d2f`, `cap-fc749882`).

---

## A. Detail: task pages

### A1. F: Owner task management (`fn-feature--cap-81273fd8.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Signed-in owner manages tasks via task screens | C | `modules/tasks/routes.py:63-195` | NEAR |
| 5 | "Owners can view **and search** their tasks from the task screens" | W | The web UI never sends `q`; only view, timezone, limit and cursor (`task-list.tsx:302`, `tasks-gadget.tsx:38`). Search exists only in the API (`routes.py:77`). | NEAR |
| 5 | Checks deadline, content and goals; updates goal progress | C | `schemas.py:18-41`, `public.py:403-409, 465-474` | WRONG (api.ts:60) |
| 5 | Each change checked valid and not conflicting | C | `public.py:548-566` | WRONG (api.ts:72) |
| 5 | History kept; checks block conflicting or invalid changes | C | soft delete, `public.py:829-832` | WRONG (api.ts:85) |
| 5 | Tasks also created when an accepted plan proposal is brought into a goal | C | `modules/goals/public.py:962-980` | NEAR |
| 5 | "Together … one place to create, review, adjust and remove" | V | | NEAR |
| 9 | Who uses it: "User" | V | | NONE |
| 15-19 | 5 use-case rows | C x5 | | OK x5 |
| 28-29 | UC-TAS-05 Goal "not stated", Actors "not determined" | V x2 | | WRONG x2 |
| 30, 35 | UC-TAS-05 "View/Search Task": trigger and step 1 "Review current task" | W x2 | That button only appears after a 409 on the completion toggle (`task-list.tsx:226-246, 357-366`). Viewing is the list and its view select (`task-list.tsx:93, 302`). | WRONG x2 |
| 36 | Instant filters must include an offset | C | `schemas.py:162-168` | OK |
| 37-39 | "validates the request", "…ValidationError raised while building task filter", "…exc is TaskMissing" | V x3 | machine text | OK x3 |
| 43 | Shows "instant filters must include a timezone offset" | W | Route returns 422 "Invalid task filters" (`routes.py:84-107`) | OK |
| 44-47 | 4x "rejected (http exception)" | V x4 | | OK x4 |
| 48 | Shows "timezone must be a valid IANA timezone" | C | `public.py:744-747` | OK |
| 49 | "rejected (task missing)" | V | | OK |
| 53-67 | Rules BR-ACC-02, GEN-35/36/37, TAS-01, 06, 09, 11, 22, 27, 29 | C x11 | | OK x10, NEAR x1 (TAS-22) |
| 58, 60, 61 | BR-TAS-02, 07, 08 | V x3 | duplicates | OK x3 |
| 66 | BR-TAS-28 shown message | W | as at line 43 | OK |
| 71, 83-85, 89 | Screens and data | C x5 | | OK x3, NONE x2 |
| **Totals** | **48** | **C 28, W 5, U 0, V 15** | | **OK 33, NEAR 5, WRONG 7, NONE 3** |

### A2. R: Owner task management (`fn-rules--cap-81273fd8.md`, 31 rules)

| Rule | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-TAS-01, 03, 06, 09, 11, 13-17, 19-23, 25-27, 29, 30 | C x20 | Cited lines verified. 10 of these are accept-plan rules (`modules/goals/public.py`, `modules/goals/schemas.py`). | OK x20 |
| BR-TAS-24 | C | Calls `stale_revision` a message, and says "update" while citing the delete lines | NEAR |
| BR-TAS-02, 04, 05, 07, 08 | V x5 | Duplicates. BR-TAS-04 still cites `modules/goals/schemas.py:76`. | OK x5 |
| BR-TAS-10 "Task index has a value limit" | V | Value (0-99) not given, `modules/goals/schemas.py:163` | OK |
| BR-TAS-31 "calculation required, no details" | V | | OK |
| BR-TAS-12 "without a goal reference … no live task" | W | The rule is task not live -> 404 (`modules/tasks/public.py:788-802`) | OK |
| BR-TAS-18 "without a locator … no matching session" | W | Task not found (`modules/tasks/public.py:530-544`) | OK |
| BR-TAS-28 shown message | W | "Invalid task filters" (`modules/tasks/routes.py:99-107`) | OK |
| **Totals** | **31: C 21, W 3, U 0, V 7** | | **OK 30, NEAR 1, WRONG 0, NONE 0** |

### A3. UC-TAS-02 Create task (`fn-uc--UC-TAS-02.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal: create from task form, validate deadline, content and entities, update goal progress | C (overclaims the goal update, see 23) | | WRONG (api.ts) |
| 9 | Actors "not determined" | V | | WRONG |
| 10, 16 | Trigger and step 1: submits task form | C x2 | `task-form.tsx:284-288` | WRONG x2 |
| 11 | Side effects: Goal | W | see line 23 | WRONG |
| 17 | due_date XOR due_at | C | | OK |
| 18 | description ≤ 10000, offset, ≤ 100 unique entities, title 1-500 | C | | NEAR |
| 19 | "Check whether the requested task cannot be found" | **W** | `create_task` never raises `TaskMissing` (`modules/tasks/public.py:448-484`) | WRONG |
| 20 | "Check whether the requested task conflicts with the current state of the record" | **W** | No revision on create. The only `TaskConflict` needs `idempotency_key`, which create never passes (`public.py:410-426, 462-464`). | WRONG |
| 21 | Create the task record | C | | OK |
| 22 | Recalculates goal progress | C (only when `goal_id` set) | `public.py:465-474` | OK |
| 23 | "Update the goal record with recalculated progress and milestones" | **W** | A new task cannot be linked by a milestone yet (`public.py:960-965`), so normally nothing changes (`modules/goals/public.py:519-528`) | OK |
| 27, 31, 32 | Due XOR message; entities not canonical; inactive goal message | C x3 | | OK x3 |
| 28-30 | 3x "rejected (http exception)" | V x3 | | OK x3 |
| 33, 34 | "Invalid task materialization idempotency scope"; "Server-generated accepted task ID is already occupied" | **W x2** | Accept-plan path only (`modules/goals/public.py:965-979`) | OK x2 |
| 35, 36, 37 | > 2 goals; > 100 linked task IDs; goal revision exhausted | **W x3** | Unreachable on create (`public.py:459-461`; `modules/goals/public.py:511-517`; see 23) | OK x3 |
| 41 | Post: record created | C | | OK |
| 42 | Post: goal updated | **W** | see 23 | OK |
| 46-48, 54-57, 61 | BR-GEN-05, 06, 08, 34-37, 58 | C x8 | | OK x8 |
| 49 | BR-GEN-11 (idempotency scope) | W | not on this path | OK |
| 50, 52 | BR-GEN-20, 26 duplicates | V x2 | | OK, WRONG |
| 51 | BR-GEN-25 "Milestone title 1-500" | **W** | It is the task title (`modules/tasks/schemas.py:18`); cited `modules/goals/schemas.py:33` is the goal title | WRONG |
| 53, 60 | BR-GEN-32/53 "could not be worded" | V x2 | | OK x2 |
| 58 | BR-GEN-39 "goal is missing for an active account" | **W** | Inverted: the goal must be active (`modules/goals/public.py:405-421, 449-450`) | OK |
| 59 | BR-GEN-40 goal revision max | W | accept-plan/reconcile rule | OK |
| 62, 63 | BR-GOA-18, 22 | W x2 | unreachable (see 35, 36) | OK x2 |
| 64, 65 | BR-GOA-38 "no details"; BR-GOA-40 "marked as complete" | V x2 | | OK x2 |
| 69 | Screen: Task form | C | | WRONG |
| **Totals** | **46** | **C 20, W 16, U 0, V 10** | | **OK 35, NEAR 1, WRONG 10, NONE 0** |

### A4. UC-TAS-03 Delete task (`fn-uc--UC-TAS-03.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal: removed from live list, history kept, conflicts blocked | C | `public.py:829-832` | WRONG |
| 9 | Actors | V | | WRONG |
| 10, 15 | Trigger and step 1 "Delete task" on Task detail | C x2 | `task-detail.tsx:107-108` (confirm dialog skipped) | WRONG x2 |
| 16, 17 | Not-found and conflict checks | C x2 | `public.py:795-828` | NEAR x2 |
| 18 | "checks whether the task request is invalid" | V | | NEAR |
| 19-21 | Marked deleted, UTC time, revision +1 | C x3 | `public.py:831-832` | OK x3 |
| 25-27 | 3x "rejected (http exception)" | V x3 | | OK x3 |
| 28 | E4 "If no goal is specified and no live task matches…" | **W** | `goal_id` is the stored link; the rule is task not live -> 404 (`public.py:788-802`) | OK |
| 29, 31 | E5 missing; E7 revision max | C x2 | | OK x2 |
| 30 | E6 "the system shows 'stale_revision'" | **W** | The user sees "Task revision is stale; no deletion was replayed." (`taskGoal.json:17`, `task-detail.tsx:158-200`). API message at `public.py:817-822`. | OK |
| 35-36 | Post: marked deleted, UTC time | C x2 | | OK x2 |
| 40-42, 44, 47, 49 | BR-GEN-35/36/37, BR-TAS-03, 22, 25 | C x6 | | OK x6 |
| 48 | BR-TAS-24 | C | | NEAR |
| 43 | BR-GEN-66 "any state -> datetime.now(UTC)" | V | Status is kept; only `deleted_at` is set | OK |
| 45, 50 | BR-TAS-04 duplicate; BR-TAS-31 | V x2 | | OK x2 |
| 46 | BR-TAS-12 | W | as on the rules page | OK |
| 54 | Screen: Task detail | C | | WRONG |
| **Totals** | **31** | **C 20, W 3, U 0, V 8** | | **OK 22, NEAR 4, WRONG 5, NONE 0** |

Not on the page:
- The confirm dialog bound to id + revision.
- The goal progress refresh (`public.py:833-846`; `taskGoal.json:113` "Linked goal progress will be refreshed").

### A5. UC-TAS-04 Update task (`fn-uc--UC-TAS-04.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal "change an existing task's details from the task list" | **W** | The list only toggles `done`/`todo` (`task-list.tsx:348-349`). Details are edited in `task-detail.tsx:357-372`, `task-form.tsx:212-213`. | WRONG |
| 9 | Actors | V | | WRONG |
| 10, 15 | Trigger and step 1 "Mark {title} {state}" | V x2 | unrendered template, `taskGoal.json:79` | WRONG x2 |
| 16-19, 23-26 | Patch needs a field; revision bound; title 1-500; 404; 409; 422 with reason | C x8 | | OK x8 |
| 27 | "rejected (task missing)" | V | | OK |
| 31 | BR-GEN-25 "Milestone title" | W | task title, `modules/tasks/schemas.py:49` | WRONG |
| 32 | BR-GEN-26 duplicate | V | | WRONG |
| 33-36, 38 | BR-GEN-35/36/37, BR-TAS-05, 21 | C x5 | | OK x5 |
| 37 | BR-TAS-18 "no matching session" | W | `public.py:530-544` | OK |
| 42 | Screen: Task list | C | | OK |
| **Totals** | **22** | **C 14, W 3, U 0, V 5** | | **OK 16, NEAR 0, WRONG 6, NONE 0** |

The page has no postcondition and no write step. The real effects are status, `completed_at`, revision +1 and goal reconcile (`public.py:603-655`).

### A6. Test scenarios: Owner task management (`fn-tests--cap-81273fd8.md`, 43 rows x 2 = 86)

| Rows | Class | Evidence / note | Cite |
|---|---|---|---|
| 5 main-flow cells "the postconditions hold"; 13 cells "; no data changed" with no message | V x18 | | NEAR x18 (api.ts) |
| Cells with a correct message (03-07, 03-08, 04-02, 01-02, 01-04 … 01-14, 02-02, 02-06, 02-07) | C x18 | | NEAR x18 |
| 02-08 … 02-12 | W x5 | Inherit UC-TAS-02 E7-E11 (not run, or unreachable, on create) | NEAR x5 |
| 01-15 "due_date and due_at are mutually exclusive" | W | The proposal validator fires first: "proposal due_date and due_at are mutually exclusive" (`modules/goals/schemas.py:194-195`) | NEAR |
| 01-16 "goal_id must identify an active goal…" | W | unreachable: the goal is already checked active (`modules/goals/public.py:1016-1019`) | NEAR |
| Coverage "—" although tests exist: 02-01, 02-02, 04-02, 01-02, 05-01 | W x5 | `tests/unit/modules/tasks/test_schemas.py:28, 57, 96`, `tests/unit/modules/goals/test_schemas.py:136`, `tests/unit/modules/tasks/test_scope.py:65` | NONE x5 |
| Other 38 coverage cells | C x38 | No delete, update-service or accept-plan tests exist | NONE x38 |
| **Totals** | **86: C 56, W 12, U 0, V 18** | | **OK 0, NEAR 43, WRONG 0, NONE 43** |

No scenario covers edit-via-form, list views, permissions, the 409 recovery UI, or done <-> `completed_at`.

## B. Detail: goal pages

### B1. F: Goal and Task Management (`fn-feature--cap-3f0d8680.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | "screens provide the interface … for these actions" | V | no antecedent | NEAR |
| 5 | Edit details and milestones from goal detail; delete from same screen | C x2 | `goal-detail.tsx:224-228, 539` | OK x2 |
| 5 | Conflicting or invalid updates blocked; delete only while it exists, revision current and not exhausted | C x2 | `modules/goals/public.py:656-672, 806-820` | WRONG x2 (api.ts) |
| 5 | Each milestone requires a title; title cannot be cleared | C x2 | `modules/goals/schemas.py:21, 84-85` | WRONG x2 (goal-title input, task form) |
| 5 | "**Milestone titles are limited to 100 characters**" | **W** | 100 is the milestone count (`modules/goals/schemas.py:40, 74`, `models.py:58`); title ≤ 500 (`schemas.py:21`) | NEAR |
| 5 | New milestone ≤ 500; ≤ 100 milestones; progress 0-100; a goal being created cannot link tasks | C x4 | `goal-form.tsx:85`, `schemas.py:37, 40`, `public.py:548-549` | OK x4 |
| 5 | "**Any request** is also rejected if a linked task has reached its maximum revision" | **W** | goal delete only: `modules/tasks/public.py:990-991` via `modules/goals/public.py:824` | OK |
| 5 | Owners review and update tasks on task screens | C | | WRONG |
| 9 | Who uses: "User" | V | | NONE |
| 15-17, 19 | UC rows GOA-02, 03, 01, 04 | C x4 | | OK x4 |
| 18 | UC-GOA-05 "View/Search Goal" | V | This is the 409 "Load current goal" button (`goal-form.tsx:117-120, 375-387`); the title duplicates UC-GOA-04 | OK |
| 28-30, 35, 36, 38 | UC-GOA-05 Goal, Actors, Trigger "Action refresh current goal", step 1, step 2 "goal is None", step 4 lookup ≤ 100 | V x6 | garbled or internal | NEAR x2, OK x4 |
| 37 | Progress formula | C | `modules/goals/public.py:473-483` | OK |
| 42, 47 | Goal missing -> rejected; BR-GOA-13 | C x2 | `modules/goals/routes.py:42-46` | OK x2 |
| 43, 81 | Shows "Linked task lookup requires at most 100 unique IDs" | **W x2** | Unreachable; the UI shows `goal.readFailed` (`goal-form.tsx:383`) | OK x2 |
| 48, 85, 77 | BR-GOA-22 (x2), lookup ≤ 100 | V x3 | internal invariant | OK x3 |
| 49, 86 | BR-GOA-40 "The item is marked as complete" | **W x2** | progress formula (`modules/goals/public.py:296-302`) | OK x2 |
| 53 | Screen "Action refresh current goal" | V | | OK |
| 67-70 | UC-GOA-04 Goal, Actors | V x2 | | NEAR x2 |
| 70, 75, 76 | UC-GOA-04 Trigger, step 1, step 2 progress | C x3 | `goal-list.tsx`, `public.py:773-784` | WRONG x2, OK |
| 90 | Screen Goal list | C | | WRONG |
| 102-105 | Screens table (3 C, 1 V) | C x3, V | | NONE x4 |
| 109-110 | Data: Goal, Task | C x2 | | OK x2 |
| **Totals** | **49** | **C 27, W 6, U 0, V 16** | | **OK 30, NEAR 6, WRONG 8, NONE 5** |

### B2. R: Goal and Task Management (`fn-rules--cap-3f0d8680.md`, 42 rules + 4 flags)

| Rule | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-GOA-01, 02, 04, 06, 07, 08, 13, 15, 16, 17, 19, 20, 25, 26, 27, 29, 31, 32, 33, 34, 42 | C x21 | Verified. BR-GOA-08 does not say it applies only to goal delete. BR-GOA-32/33 are task-update rules. | OK |
| BR-GOA-05 "Milestone title is required" | C | `modules/goals/schemas.py:21`; cites goal-title input and task form | WRONG |
| BR-GOA-14 "goal **update** rejected … stale_revision" | C | true at `modules/goals/public.py:656-661`, but cites `delete_goal` (809-814) and duplicates BR-GOA-29 | NEAR |
| BR-GOA-28 task export rejected | C | `modules/tasks/public.py:154-155`; cites goal code | WRONG |
| BR-GOA-36 "clear a task's status" | C | `modules/tasks/schemas.py:74-75`; cites goal code `modules/goals/public.py:671-672` | WRONG |
| BR-GOA-37 completion timestamp set to now | C | create line only; the update transition is at `modules/tasks/public.py:515-522` | NEAR |
| BR-GOA-03 "Milestones at most 100 characters long" | **W** | count read as length (`modules/goals/schemas.py:21, 40`) | NEAR |
| BR-GOA-21 rejected when duplicate tasks | **W** | de-duplicated, allowed (`modules/goals/public.py:603-614`) | OK |
| BR-GOA-23 "a goal's next due date and next due time" | **W** | task rule (`modules/tasks/public.py:613-614`); goals have only `deadline` (`modules/goals/schemas.py:36`) | OK |
| BR-GOA-30 "goal operation rejected with record_changed" | **W** | task-export validation returning `valid=False` (`modules/tasks/public.py:253-255`) | OK |
| BR-GOA-40 "The item is marked as complete" | **W** | progress formula (`modules/goals/public.py:296-302`) | OK |
| Flags on BR-GOA-01, 02, 04 | **W x3** | API, DB and UI agree (`modules/goals/schemas.py:21, 37, 40`, `models.py:47, 58`, `goal-form.tsx:85, 87, 221-222`) | NONE x3 |
| Flag on BR-GOA-05 | V | unexplained | NONE |
| BR-GOA-09, 10, 11, 12 "could not be worded" | V x4 | Task export owner missing; owner unavailable; snapshot count changed; no-op patch (`modules/goals/schemas.py:82-83`) | OK |
| BR-GOA-18, 22, 24 | V x3 | internal invariants (`modules/goals/public.py:497, 314, 622`) | OK |
| BR-GOA-35, 38, 39, 41 | V x4 | garbled or "no specific details" | OK |
| **Totals** | **46: C 26, W 8, U 0, V 12** | | **OK 36, NEAR 3, WRONG 3, NONE 4** |

### B3. UC-GOA-01 Create goal (`fn-uc--UC-GOA-01.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8, 9 | Goal "The system creates Goal."; Actors | V x2 | | NEAR x2 |
| 10, 15 | Trigger and step 1 "Create goal" | C x2 | `goal-form.tsx:320`, `taskGoal.json:133` | WRONG x2 |
| 16, 18-20 | Steps 2, 4, 5, 6 | C x4 | | OK x4 |
| 17 | Step 3 "milestones must be at most 100 characters long…" | **W** | `modules/goals/schemas.py:21, 40` | NEAR |
| 21 | Progress formula | C | only when not manual (`modules/goals/public.py:571-573`) | NEAR |
| 25-28 | E1-E4: unique milestone IDs, task link, 100 references, canonical entities | C x4 | | OK x4 |
| 32 | Post: goal record created | C | | OK |
| 36 | BR-GEN-25 milestone title 1-500 | C | `modules/goals/schemas.py:21` | NEAR |
| 37 | BR-GEN-26 duplicate | V | | NEAR |
| 38, 40-43 | BR-GEN-34, BR-GOA-04, 07, 19, 20 | C x5 | | OK x5 |
| 39, 44 | BR-GOA-03, BR-GOA-40 | W x2 | | NEAR, OK |
| **Totals** | **24: C 18, W 3, U 0, V 3** | | | **OK 15, NEAR 7, WRONG 2, NONE 0** |

Nothing from not-found or stale-revision is misplaced under create. Not shown:
- Title > 500 or empty; description/outcome > 10000; duplicate `entity_ids` (`modules/goals/schemas.py:33-35, 57-58`).
- 403 without write access.
- "Could not save the goal changes." (`taskGoal.json:41`).

### B4. UC-GOA-03 Update goal (`fn-uc--UC-GOA-03.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal: edit details and milestones with revision checks | C | | NEAR |
| 9 | Actors | V | | NEAR |
| 10, 15 | Trigger and step 1 "Edit goal" on Goal detail | C x2 | `goal-detail.tsx:224-225` | WRONG x2 |
| 16-21 | No-op patch, revision ≥ 1, stale, exhausted, progress, save | C x6 | step 6 only when not manual (`modules/goals/public.py:710-714`) | OK x6 |
| 25-30, 33, 35, 36 | E1-E6, E9, E11, E12 | C x9 | | OK x9 |
| 31 | E7 "any milestone task is linked more than once" | **W** | de-duplicated (`modules/goals/public.py:603-614`) | OK |
| 32, 34 | E8 historical links; E10 lookup ≤ 100 | V x2 | unreachable invariants | OK x2 |
| 40 | Postcondition | C | | OK |
| 44-46, 48-49, 53-54, 58 | BR-GEN-34, GEN-56, GOA-06, 15, 16, 29, 31, TAS-04 | C x8 | | OK x8 |
| 47, 51, 52, 56 | BR-GOA-12, 22, 24, 38 | V x4 | | OK x4 |
| 50 | BR-GOA-21 | W | duplicates allowed | OK |
| 55 | BR-GOA-36 "clear a task's status" under Update goal | **W** | task rule (`modules/tasks/schemas.py:74-75`); cited code is the goal's own check (`modules/goals/public.py:671-672`) | OK |
| 57 | BR-GOA-40 | W | | OK |
| 62 | Screen Goal detail | C | | WRONG |
| **Totals** | **39: C 28, W 4, U 0, V 7** | | | **OK 34, NEAR 2, WRONG 3, NONE 0** |

Not shown:
- The 409 UX: draft retained, "Load current goal" (`goal-form.tsx:95-131, 371, 425-429`, `taskGoal.json:34`).
- `manual_progress` cannot be cleared (`modules/goals/schemas.py:88-89`).
- Duplicate `entity_ids` (`:90-91`).
- Revision +1 (`modules/goals/public.py:715`).
- Linked milestones take their completion from the task (`:631-633`).
- The milestone toggle uses `updateGoal` (`goal-detail.tsx:305-307`).

### B5. UC-TAS-01 Accept plan proposal into goal tasks (`fn-uc--UC-TAS-01.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal "The system creates Task." | V | It also appends milestones, bumps the goal revision and stores a manifest (`modules/goals/public.py:1089-1102`) | NEAR |
| 9, 13 | Actors; "+2 more in the rule catalogue" | V x2 | meta-text | NEAR x2 |
| 10, 17 | Trigger and step 1 "Accept plan" on Proposal review | C x2 | `taskGoal.json:150`; confirm dialog skipped | WRONG x2 |
| 18, 20-24 | due_at offset, goal exists, ≤ 100 entities, task field checks, task created, progress | C x6 | `modules/goals/public.py:963-980`, `modules/tasks/schemas.py:18-40` | OK x6 |
| 19 | "task index within its allowed limit" | V | no value given (0-99, `modules/goals/schemas.py:163`) | OK |
| 28-30, 33-40 | A1-A3, A6-A13 | C x11 | verified | OK x11 |
| 31, 32 | A4 manifest > 100 (invariant); A5 condition not named | V x2 | The UI shows `proposal.conflict` (`proposal-review.tsx:117`) | OK x2 |
| 41 | A14 "due_date and due_at are mutually exclusive" | **W** | "proposal due_date and due_at are mutually exclusive" (`modules/goals/schemas.py:194-195`) | WRONG |
| 42 | A15 inactive-goal message | V | unreachable (`modules/goals/public.py:1016`) | OK |
| 46 | Post: creates the Task | C | incomplete | OK |
| 50-75 | BR-GEN-05, 06, 08, 34, 40, 56, 58; BR-TAS-13, 14, 15, 16, 19, 20, 23, 26, 30 | C x16 | | OK x16 |
| 55 | BR-GEN-25 milestone title 1-500 | C | ProposalMilestone, `modules/goals/schemas.py:160` | NEAR |
| 53-54, 56-57, 61, 65, 70 | BR-GEN-11, 20, 26, 32, 53, BR-TAS-10, 17 | V x7 | duplicates, invariants, no value | OK x6, NEAR x1 |
| 59 | BR-GEN-39 "goal missing for an active account" | **W** | inverted (`modules/goals/public.py:412-421`) | OK |
| 64 | BR-GOA-40 | W | | OK |
| 79 | Screen Proposal review | C | | WRONG |
| 87 | Open question "+2 more…" | V | meta | NEAR |
| **Totals** | **56: C 38, W 3, U 0, V 15** | | | **OK 46, NEAR 6, WRONG 4, NONE 0** |

"AI-proposed" is gone; the code calls proposals owner-prepared (`taskGoal.json:48`). Not shown:
- Idempotent replay with `already_accepted`, checked first (`modules/goals/public.py:1053-1065`).
- The confirm dialog (`taskGoal.json:152`), the receipt (`proposal-review.tsx:80-93`), and the 409 review (`:98-139`).
- Proposal bounds (`modules/goals/schemas.py:200-207`).

## C2. Detail: auth pages

### C2.1 F: Account authentication and session management (`fn-feature--cap-fc749882.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Sign in with email+password or Google | C | `core/auth/routes.py:294, 886-922` | WRONG (cites `change-password-dialog.tsx:39`, `routes.py:1256`) |
| 5 | Identifier up to 320 characters | C | `core/auth/schemas.py:63` | OK |
| 5 | "Sign-in with a password … passwords must be between 12 and 128 characters" | **W** | Login 1-128 (`schemas.py:62`); 12-128 is recovery / invitation (`core/auth/recovery.py:30-31`, `core/auth/public.py:369-370`) | WRONG |
| 5 | Google sign-in start needs allowed client + valid proof | C | `routes.py:718-722` | NEAR |
| 5 | Session still valid; end own session; revoke one / all other sessions; revoking removes the session; reauth for sensitive actions; change password needs signed-in user and new ≥ 12 | C x6 | `routes.py:1153-1183, 1186-1200, 1237-1277, 630-647, 650-695`, `schemas.py:100` | OK x6 |
| 5 | Remove Google link if another sign-in method remains | C (omits recent reauth, `routes.py:1142`) | `routes.py:1146-1147` | NEAR |
| 5 | "Together, these capabilities protect…" | V | | WRONG |
| 16-24 | UC rows AUT-08/01/04/05/07/09 | C x6 | | OK x6 |
| 18, 19, 22 | UC rows AUT-02, 03, 06, actor "External client" | W x3 | account UI drives them (`apps/web/src/modules/account/google-link.tsx:113-133`) | OK x3 |
| 30 | Screen: Change password dialog | C (fixed) | | OK |
| 34-35 | Data: Login Session, Account Owner | C x2 | `core/auth/models.py:19-64` | OK x2 |
| 36 | Data: "identity" | V | | NONE |
| **Totals** | **25** | **C 19, W 4, U 0, V 2** | | **OK 19, NEAR 2, WRONG 3, NONE 1** |

### C2.2 R: Account authentication and session management (`fn-rules--cap-fc749882.md`, 53 rules + 2 flags)

| Rule | Class | Evidence / note |
|---|---|---|
| BR-AUT-02, 03, 05, 06, 07, 11, 12, 13, 14, 17, 18, 22, 25, 27, 28, 32, 34, 35, 36, 38, 40, 41, 43, 45, 49, 52 | C x26 | Cited lines verified. BR-AUT-52's message reaches the API caller only; the UI shows a generic failure (`change-password-dialog.tsx:54-55`). |
| BR-AUT-01 "Password.mismatch" | V | raw i18n key; the rule is that the confirmation must equal the new password (`change-password-dialog.tsx:72`). Cite NEAR. |
| BR-AUT-01 flag | V | |
| **BR-AUT-06 flag "Inconsistency"** | **W** | The back end also requires ≥ 12 (`core/auth/schemas.py:100`). Round one's flag, moved. |
| BR-AUT-04, 10 | V x2 | duplicates of 03 and 07 |
| BR-AUT-08 "Purpose must match the required format" | V | does not say `login\|link\|invitation` (`core/auth/google_schemas.py:7`) |
| BR-AUT-09, 16, 29, 31, 44, 50, 51 | V x7 | internal programming guards (`core/auth/public.py:371-372, 317-318, 241-249, 162-163, 232-240, 230-231`, `routes.py:943-944`) |
| BR-AUT-19, 20, 21, 23, 24, 33, 39, 46, 47 | V x9 | "could not be worded". They are: link without session -> 401 (`routes.py:736-737`); revoke current -> 409 (`:1266-1267`); CSRF mismatch -> 403 (`public.py:340-343`); CSRF lock retry (`routes.py:545-569`); invariant (`:1174-1175`); Google subject linked elsewhere (`:951-953`); last sign-in method -> 409 (`:1146-1147`); invitation needs multi-workspace -> 403 (`:725-726`); state not stored -> 503 (`:763-764`) |
| BR-AUT-37 "requesting record is not an operator" | V | The rule is that legacy owner-only endpoints accept account 1 only (`core/auth/dependencies.py:98-105`) |
| **BR-AUT-15** "rejected when there is no acting user" | **W** | Inverted (`core/auth/public.py:326-327` returns None; 401s at `:340, 347-348`) |
| **BR-AUT-26** "Sign-in rejected with 'Invalid verified Google identity'" | **W** | invitation provisioning (`core/auth/public.py:352-383`), not Google login (`routes.py:886-922`) |
| **BR-AUT-30** "remaining attempt count > 0" | **W** | `remaining` is the lock TTL in seconds (`routes.py:193-205`) |
| **BR-AUT-42** "Sign-in fails with '_PASSWORD_INCORRECT'" | **W** | reauthentication; "Password is incorrect" (`routes.py:630-645, 68`) |
| **BR-AUT-48** "Sign-in rejected when identity does not belong to the workspace owner" | **W** | Google link branch, issuer/subject match (`routes.py:925-979`) |
| **BR-AUT-53** "No business calculation is defined" | **W** | `min(2**(failures-3), 900)` on the cited line (`routes.py:221-227`) |
| **Totals** | **55: C 26, W 7, U 0, V 22 (40%)**. Cite: **OK 52, NEAR 1, WRONG 0, NONE 2** |

### C2.3 UC-AUT-04 Authenticate account owner with password (`fn-uc--UC-AUT-04.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8-10 | Goal, Actors, Trigger POST /login | C x3 | `apps/web/src/app/(public)/login/page.tsx:310-311` | OK x3 |
| 15, 17-19, 21-22 | Steps 1, 3 (identifier ≤ 320, password ≥ 1), 4-5 (CSRF), 7 (read owner), 8 (create session) | C x6 | `schemas.py:62-63`, `dependencies.py:65-74`, `routes.py:355-366, 404-415` | OK x6 |
| 16 | Step 2 "Password must be at least 12 characters long" | **W** | Login minimum is 1 (`schemas.py:62`); 12 is `SetupRequest` (`:35`). Contradicts step 3. | WRONG |
| 20 | Step 6 attempts checked "across all addresses" | **W** | login exempt from the global cap (`routes.py:151-153, 168`) | OK |
| 23 | Step 9 backoff delay as a main-flow step | **W** | set on failure only; success deletes counters (`routes.py:218-227, 323-330`) | OK |
| 27-29, 31 | E1 CSRF not configured 503; E2 rate caps; E3 lock remaining; E5 incorrect | C x4 | `dependencies.py:57-58`, `routes.py:168-173, 200-205, 372-373` | OK x4 |
| 30 | E4 "Invalid email identifier" | **W** | swallowed, 401 "Email or password is incorrect" (`routes.py:360-364`) | OK |
| 32 | E6 "If the condition is not met…" | V | | OK |
| 33 | E7 "Password must contain 12 to 128 characters" | **W** | not on login (`schemas.py:62`; `recovery.py:30-31`) | WRONG |
| 37 | Post: new session | C | | OK |
| 41-58 | BR-AUT-02, 13, 41; BR-GEN-01, 38, 45, 51, 54, 74, 76 | C x10 | | OK x10 |
| 47 | BR-GEN-15 current password 1-128 | C (rule of reauth / delete-account) | `google_schemas.py:27` | WRONG |
| 43, 45 | BR-AUT-30, BR-AUT-53 | W x2 | see rules page | OK x2 |
| 48-53, 56 | BR-GEN-16 duplicate; GEN-30, 43, 48 "could not be worded"; GEN-73 "custom check" | V x5 | | OK x5 |
| **Totals** | **38** | **C 25, W 7, U 0, V 6** | | **OK 35, NEAR 0, WRONG 3, NONE 0** |

### C2.4 UC-AUT-09 Change account password (`fn-uc--UC-AUT-09.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal: replace password after auth, CSRF and policy checks | C (omits the current-password check) | `routes.py:650-695` | OK |
| 9 | Actors | V | | NEAR |
| 10, 15 | Trigger and step 1: "Change password" on the dialog | C x2 (fixed) | `change-password-dialog.tsx:147-149` | NEAR x2 |
| 16-20 | New ≥ 12; attempt limits; read owner; CSRF bound to session; new must differ | C x5 | `schemas.py:100`, `routes.py:666, 168-173, 533-541, 672-675` | OK x5 |
| 21, 34 | Step 7 and postcondition "writes Login Session records by creating or deleting them" | V x2 | Does not say that **all** sessions are deleted and a new one issued, or that the hash is replaced (`routes.py:676-690`) | OK x2 |
| 25-26, 28-30 | E1 429; E2 401; E4 CSRF invalid; E5 CSRF not configured; E6 same password 422 | C x5 | | OK x5 |
| 27 | E3 "email … longer than 320 … Invalid email identifier" | **W** | no email input; a bad stored email gives 401 "Authentication required" (`core/auth/public.py:83-88`) | OK |
| 38-50 | BR-AUT-05, 06, 52; BR-GEN-31, 38, 45, 51, 54 | C x8 | | OK x8 |
| 41-48 | BR-GEN-01 (email rule, no email here), GEN-30, 33, 43, 48 | V x5 | | OK x5 |
| 54 | Screen: Change password dialog | C | | OK |
| **Totals** | **31** | **C 22, W 1, U 0, V 8** | | **OK 28, NEAR 3, WRONG 0, NONE 0** |

## A5. Lifecycles

**Lifecycle: Task (`fn-lifecycle--Task.md`)** has 3 statements.

| Line | Statement | Class | Evidence | Cite |
|---|---|---|---|---|
| 5 | "This page lists the states of Task and the changes between them" | V | meta | NEAR (`types.ts:9-23` is the Task type; the status union is `types.ts:4`) |
| 9-19 | State list: blocked, cancelled, done, in_progress, inbox, todo (headings with no text, counted once because they are the only content) | C | `apps/web/src/modules/tasks/types.ts:4`, `modules/tasks/models.py:39` | NONE |
| 23-25 | Empty diagram (no transitions) | W | Create sets a status, default `inbox` (`modules/tasks/schemas.py:20`); patch sets any status (`:50`); the list toggles done/todo (`task-list.tsx:349`); done sets `completed_at` and others clear it (`modules/tasks/public.py:515-522`); the DB enforces the pair (`modules/tasks/models.py:48`) | NONE |

The six false "No change into or out of X is found in code" lines and the "No transition" note are gone, so W fell from 7 to 1. But the page still conveys "no transitions".

**Not counted, same heading "Lifecycle: Task" (both existed in round one):**
- `fn-lifecycle--Task-status.md`: diagram `[*] --> inbox` only. C for the API, but the form defaults to `todo` (`task-form.tsx:248`).
- `fn-lifecycle--Task-deleted_at.md`: names the expression `datetime.now(UTC)` as a state (V), and says "Deletion is the only task state change described in the available records" (W, same evidence as above). The text was reworded since round one; the content did not change.

**Lifecycle: Goal (`fn-lifecycle--Goal.md`)** is byte-identical to round one and has 3 statements.
- Purpose line: V, cite OK (`modules/goals/models.py:30-112`).
- Empty States section: W, because `completed`, `paused` and `cancelled` exist (`modules/goals/schemas.py:12`, `modules/goals/models.py:43`) and any status can be patched (`modules/goals/schemas.py:73`). Cite NONE.
- Diagram `[*] --> active`: C (`modules/goals/models.py:98`). Cite NONE.
