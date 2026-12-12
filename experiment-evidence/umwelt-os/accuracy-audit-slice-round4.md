# Accuracy audit, round 4: Umwelt-OS slice wiki (functional pages)

## Scope

- **Source checked:** `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c`. Every `file:line` below is repository-relative at that commit. Web paths are shortened: `web/` = `apps/web/src/modules/`, `locales/` = `apps/web/locales/en-us/`.
- **Pages:** the `fn-*.md` files in `slice7-functional_pages/`. Round one: `accuracy-audit-slice.md` (`slice3`). Round two: `accuracy-audit-slice-round2.md` (`slice5`). Round three: `accuracy-audit-slice-round3.md` (`slice6`).
- **Method:** the same as round three, unchanged.
  - Every factual statement is counted, except headings, Confidence lines, Id lines, Traceability tables, "Test Scenarios" link lines and "see rules page" link lines.
  - Classes: **C** correct, **W** wrong, **U** unsupported, **V** vague. Citations: **OK**, **NEAR**, **WRONG**, **NONE**.
  - A negative claim is W when the code has the thing. Test rows count as two statements (scenario/expected, coverage).
  - Internal caller-contract guards a user can never trigger are V. A check listed under a use case whose **server code path** never runs it, or can never trigger it there, is W. A server check that does run on the endpoint stays C even when this screen never sends a payload that triggers it (that is reported under usefulness).
  - Duplicates of a rule already counted are V. A rule whose text is true but sits under the wrong use case is C; W when it cannot happen on that path.
  - Checks marked "(only when `idempotency_key is not None`)" under Create task are V (qualified, not part of this use case), as round three classed the "for a task created from an accepted plan" wording.
- **Citation convention for `api.ts` and other wrappers** (as round three): NEAR when the statement only names the operation or the actor (Goal and Actors lines); WRONG when it is about a UI element (trigger, step 1, screen), a precondition, a rule or an effect. Round three applied this unevenly to Goal/Actors lines (some WRONG, most NEAR); round four uses NEAR for all of them. The effect on totals is at most 6 citations.

### Sample, and how it maps to round three

| Round-three page | Round-four page (file) | Note |
|---|---|---|
| F: Owner task management | F: Owner **task and goal** management (`fn-feature--cap-81273fd8.md`) | same key, renamed |
| F: Goal and task management | F: Owner **goal and task** management (`fn-feature--cap-3f0d8680.md`) | same key, renamed |
| F: Account authentication and session management | same (`fn-feature--cap-fc749882.md`) | |
| R: tasks / goals / auth | same files `fn-rules--cap-81273fd8.md`, `-3f0d8680.md`, `-fc749882.md` | tasks page 41 to 60 rules; goals 20 to 25; auth 31 to 34 |
| UC-TAS-03 Delete task | same key | |
| UC-TAS-02 Create task | same key | |
| UC-TAS-04 Mark task state (Task list) | same key | |
| UC-TAS-05 Update task (Task form) | UC-TAS-05 Update a task from the task form | |
| UC-GOA-03 Edit goal | UC-GOA-03 **Update** goal | same subject |
| UC-GOA-01 Create goal | same key | |
| UC-TAS-01 Accept plan proposal into tasks | UC-TAS-01 Accept proposed plan as tasks | |
| UC-AUT-09 Change account password | **UC-AUT-10** Change account password | key changed (UC-AUT-09 is now "Revoke another login session") |
| UC-AUT-04 Sign in user with email and password | **UC-AUT-05** Authenticate owner sign-in with password | key changed (UC-AUT-04 is now "Unlink Google") |
| Lifecycle: Task, Lifecycle: Goal | same files | both rewritten (states listed, Task has a change sentence) |
| Test scenarios: Owner task management | same file (`fn-tests--cap-81273fd8.md`) | 37 to 70 rows |

Extra groups, reported separately so the main totals stay comparable:
- **Lifecycle group:** all five `fn-lifecycle--*.md` pages (Task, Goal, Owner, AccountDeletionOperation-phase, AccountDeletionOperation-status). Task and Goal are therefore in both the main sample and this group.
- **Catch-all sample:** 40 of the 88 rules in `fn-rules--cap-gen.md`, taken evenly (row index `floor(k*88/40)+1`, k = 0…39): BR-GEN-01, 03, 05, 07, 09, 12, 14, 16, 18, 20, 23, 25, 27, 29, 31, 34, 36, 38, 40, 42, 45, 47, 49, 51, 53, 56, 58, 60, 62, 64, 67, 69, 71, 73, 75, 78, 80, 82, 84, 86.

Also read but not counted: `fn-uc--UC-GOA-02.md` (delete goal), `fn-uc--UC-AUT-07.md` (reauth), the other rules pages (for misplaced rules), `fn-overview.md`.

## C. Totals

### Per page (main sample)

| Page | R3 Stmts | R3 C / W / U / V | R4 Stmts | R4 C / W / U / V | R4 Cite OK / NEAR / WRONG / NONE |
|---|---|---|---|---|---|
| F: tasks | 46 | 30 / 5 / 1 / 10 | 45 | 25 / 5 / 1 / 14 | 33 / 7 / 3 / 2 |
| F: goals | 50 | 30 / 4 / 0 / 16 | 48 | 27 / 4 / 1 / 16 | 27 / 6 / 8 / 7 |
| F: auth | 30 | 19 / 8 / 0 / 3 | 32 | 19 / 9 / 0 / 4 | 22 / 4 / 1 / 5 |
| R: tasks | 41 | 23 / 4 / 0 / 14 | 60 | 32 / 7 / 0 / 21 | 55 / 4 / 1 / 0 |
| R: goals | 21 | 17 / 2 / 0 / 2 | 25 | 18 / 3 / 0 / 4 | 24 / 1 / 0 / 0 |
| R: auth | 32 | 19 / 5 / 0 / 8 | 34 | 24 / 1 / 0 / 9 | 34 / 0 / 0 / 0 |
| Delete task | 26 | 18 / 3 / 0 / 5 | 42 | 24 / 11 / 0 / 7 | 34 / 3 / 5 / 0 |
| Create task | 41 | 18 / 13 / 0 / 10 | 48 | 22 / 14 / 0 / 12 | 41 / 3 / 4 / 0 |
| Mark task state (list) | 16 | 10 / 2 / 0 / 4 | 56 | 36 / 10 / 0 / 10 | 48 / 5 / 3 / 0 |
| Update task (form) | 16 | 10 / 2 / 0 / 4 | 56 | 37 / 11 / 0 / 8 | 47 / 5 / 4 / 0 |
| Update goal | 40 | 31 / 3 / 0 / 6 | 40 | 26 / 4 / 0 / 10 | 30 / 7 / 3 / 0 |
| Create goal | 25 | 21 / 2 / 0 / 2 | 25 | 21 / 1 / 0 / 3 | 21 / 3 / 1 / 0 |
| Accept plan | 58 | 40 / 3 / 0 / 15 | 60 | 39 / 3 / 1 / 17 | 50 / 5 / 5 / 0 |
| Change password | 32 | 27 / 2 / 0 / 3 | 32 | 26 / 2 / 0 / 4 | 28 / 4 / 0 / 0 |
| Login | 38 | 25 / 9 / 0 / 4 | 37 | 25 / 8 / 0 / 4 | 33 / 2 / 2 / 0 |
| Lifecycle: Task | 3 | 1 / 1 / 0 / 1 | 10 | 6 / 2 / 0 / 2 | 10 / 0 / 0 / 0 |
| Lifecycle: Goal | 3 | 1 / 1 / 0 / 1 | 8 | 6 / 1 / 0 / 1 | 7 / 1 / 0 / 0 |
| Tests: tasks | 74 | 47 / 14 / 0 / 13 | 140 | 96 / 27 / 0 / 17 | 0 / 70 / 0 / 70 |
| **Total** | **592** | **387 / 83 / 1 / 121** | **798** | **509 / 123 / 3 / 163** | **544 / 130 / 40 / 84** |

### Overall, four rounds

| | Pages | Stmts | Correct | Wrong | Unsupported | Vague | Cite OK | NEAR | WRONG | NONE |
|---|---|---|---|---|---|---|---|---|---|---|
| Round 1 | 16 | 299 | 167 (55.9%) | 62 (20.7%) | 2 (0.7%) | 68 (22.7%) | 168 (56.2%) | 45 (15.1%) | 63 (21.1%) | 23 (7.7%) |
| Round 2 | 17 | 633 | 390 (61.6%) | 87 (13.7%) | 0 | 156 (24.6%) | 432 (68.2%) | 85 (13.4%) | 54 (8.5%) | 62 (9.8%) |
| Round 3 | 18 | 592 | 387 (65.4%) | 83 (14.0%) | 1 (0.2%) | 121 (20.4%) | 396 (66.9%) | 81 (13.7%) | 60 (10.1%) | 55 (9.3%) |
| **Round 4** | 18 | **798** | **509 (63.8%)** | **123 (15.4%)** | **3 (0.4%)** | **163 (20.4%)** | **544 (68.2%)** | **130 (16.3%)** | **40 (5.0%)** | **84 (10.5%)** |
| Round 3 without test page | 17 | 518 | 65.6% | 13.3% | 0.2% | 20.8% | — | — | — | — |
| Round 4 without test page | 17 | 658 | 413 (62.8%) | 96 (14.6%) | 3 (0.5%) | 146 (22.2%) | 544 (82.7%) | 60 (9.1%) | 40 (6.1%) | 14 (2.1%) |

### Separate groups

| Group | Stmts | C / W / U / V | % C / % W | Cite OK / NEAR / WRONG / NONE |
|---|---|---|---|---|
| Lifecycle pages (all 5) | 54 | 33 / 11 / 0 / 10 | 61.1% / 20.4% | 43 / 1 / 0 / 10 |
| — Task | 10 | 6 / 2 / 0 / 2 | | 10 / 0 / 0 / 0 |
| — Goal | 8 | 6 / 1 / 0 / 1 | | 7 / 1 / 0 / 0 |
| — Owner | 13 | 10 / 1 / 0 / 2 | | 10 / 0 / 0 / 3 |
| — AccountDeletionOperation (phase) | 9 | 2 / 4 / 0 / 3 | | 7 / 0 / 0 / 2 |
| — AccountDeletionOperation (status) | 14 | 9 / 3 / 0 / 2 | | 9 / 0 / 0 / 5 |
| Catch-all sample (40 of 88 rules) | 40 | 26 / 0 / 1 / 13 | 65.0% / 0% | 38 / 1 / 1 / 0 |

**Reading the numbers:**
- **Correct share down 1.6 points, wrong share up 1.4 points** (65.4% to 63.8%; 14.0% to 15.4%). 40 more wrong statements (83 to 123).
- **The growth is in task mutation pages.** Delete, Mark and Update grew from 58 to 154 statements because they now list the full server path. That fixed real gaps (stale and exhausted revision, write step, goal side effect), but the same pass copied every guard of the goal-lock and reconcile helpers onto each page ("> 2 distinct goals", "reconciliation bounded to two goals", "Linked task lookup ≤ 100 IDs", "Goal link is missing or foreign" on delete). Those guards cannot fire on these paths. They account for 22 of the new W (pages plus test rows).
- **The second W driver is invented states.** "complete, completed" now appear as task and goal states in BR-GOA-24, BR-TAS-51, BR-TAS-54, BR-TAS-59 on 12 pages, including both lifecycle pages.
- **Citations improved clearly.** WRONG 10.1% to 5.0%. Every "Requires workspace write/observer read/account write" now cites the FastAPI route line instead of `api.ts`; "Requires get auth redis" is gone.
- **Auth improved, goals stable.** The false "current password 12-128" rules (round three E1) and the false BR-GOA-03 inconsistency flag are gone; title labels are right everywhere (task, goal, milestone).
- **Lifecycle pages are the weakest group** (20.4% W): wrong state lists for the deletion phase, "any → X" transitions that the code forbids, and a Task page that says "Mark task state" can set any of six states.

## D. Status of round-three items

### The 15 round-two errors (N1–N15)

| # | Item | Status | Evidence (round-four page; code) |
|---|---|---|---|
| N1 | Create task lists accept-plan-only and unreachable checks | **STILL THERE** | Unreachable now: E2 "> 2 distinct goals", E6 "reconciliation bounded to two goals", E7 "Linked task lookup ≤ 100", E8 "Goal revision exhausted" (was 3, now 4), plus BR-TAS-10/25/29/30, BR-GEN-56, tests 02-03, 02-07…02-09. Steps 5-6, E9-E10, tests 02-10/11 are idempotency checks qualified "(only when `idempotency_key is not None`)"; the create route never passes a key. Code: `modules/tasks/public.py:448-484` (one goal, no key), `:410-426`, `modules/goals/public.py:432, 497, 511-517, 527-534` |
| N2 | Login "password 12 to 128" | **PARTLY** | Current-password rules fixed (BR-AUT-06/07/08, F: auth "Reauthentication passwords 1-128"). Still in UC-AUT-05 E7 ("Password must contain 12 to 128", citing `core/auth/recovery.py:30-31`, `core/auth/public.py:369-370`) and in UC-AUT-07 (reauth). `core/auth/schemas.py:62`, `core/auth/google_schemas.py:27` |
| N3 | Milestone titles ≤ 100 | **FIXED** (stays) | BR-GOA-02/03 are counts; BR-GOA-07 "Milestone title ≤ 500". `modules/goals/schemas.py:21, 40` |
| N4 | Create "updates the Goal"; update/delete silent | **PARTLY** | Update and delete now say "Side effects (conditional): Goal", "recalculates the goal progress", "may update the Goal". Correct (`modules/tasks/public.py:641-655, 833-846`). Create still hedges "may update the goal" (E7 of round three). |
| N5 | Linked task revision exhausted | **FIXED** (stays) | Now BR-GOA-10 under Delete goal, correct. `modules/tasks/public.py:990-991` |
| N6 | Login attempts "across all addresses" | **WORSE** | UC-AUT-05 step 6 "for the address or globally" and now also E2 "or the global attempt limit is exceeded" (was correct in round three). Login has no global cap. `core/auth/routes.py:151-153, 168` |
| N7 | BR-AUT-26/48 as sign-in | **FIXED** (stays) | BR-GEN-62 neutral. |
| N8 | Goal missing for active account | **FIXED** (stays) | BR-TAS-24. `modules/goals/public.py:412-421` |
| N9 | "no acting user" inverted | **FIXED** (stays) | BR-GEN-38. `core/auth/public.py:347-348` |
| N10 | Milestone task "linked more than once" | **STILL THERE** | UC-GOA-03 E7 and BR-GOA-18 "or with duplicate tasks". IDs are de-duplicated first. `modules/goals/public.py:612-614` |
| N11 | "No goal specified" / "no locator … session" | **PARTLY, rule worse** | Delete step 2 and E1 now neutral. BR-TAS-34 (update) unchanged. **BR-TAS-26 (delete) is now inverted**: "Rejected when no goal is linked and a live task is found by the lookup"; code rejects when no live task is found. `modules/tasks/public.py:795-802, 537-544` |
| N12 | Task rules as goal rules; false flags | **PARTLY** | No flags on any sampled rules page. Goal rules page still carries task-operation rules BR-GOA-23/24 ("deleting a task, marking a task …") and the accept-plan UI check BR-GOA-05. |
| N13 | Task title as "Milestone title" | **FIXED** | BR-TAS-18…21 "Task title", BR-GOA-06/08 "Goal title", BR-GOA-07 "Milestone title". `modules/tasks/schemas.py:18, 49`, `modules/goals/schemas.py:21, 33` |
| N14 | "marked as complete" | **WORSE** | BR-GOA-24 "A goal's status is evaluated against the states complete and completed whenever goals or tasks are deleted, updated, marked, created, accepted in a plan, viewed, or searched" (10 pages). Spread to task rules: BR-TAS-51 "states: complete, completed, done", BR-TAS-54, BR-TAS-59, and into both lifecycle pages. Code: progress = share of milestones with `completed is True` (`modules/goals/public.py:296-302`); the only task completion state is `done` (`modules/tasks/public.py:438, 515-522, 628-629`). |
| N15 | Wrong user-visible messages | **PARTLY** | (a) Delete: "stale_revision" now named as the conflict code: fixed. (b) Instant-filter message: STILL (UC-TAS-06 E1, BR-TAS-48; route returns "Invalid task filters", `modules/tasks/routes.py:99-107`). (c) Proposal due XOR: UC-TAS-01 now paraphrases correctly (but cites `modules/tasks/schemas.py:37-38`); BR-TAS-39 on UC-TAS-01 and test 01-15 still quote the task message (`modules/goals/schemas.py:194-195`). (d) "View/Search Task": STILL, step 1 "['Review current task', 'fetch tasks']". |

### Round-three gaps G1–G10

| # | Gap | Status | Evidence |
|---|---|---|---|
| G1 | Goal rules page content | **PARTLY (better)** | 25 rules; adds unique milestone IDs, status cannot be cleared, 100-reference rules, detach exhaustion. Still absent: description/outcome ≤ 10000, duplicate `entity_ids` ("entity_ids must contain unique IDs"), `manual_progress` cannot be cleared, progress only in manual mode. `modules/goals/schemas.py:34-35, 57-58, 88-91`, `modules/goals/public.py:710-714` |
| G2 | Edit-task use case | **PARTLY (better)** | UC-TAS-05 now has the write step, the goal effect, and stale/exhausted/link-changed exceptions with messages. Still a copy of UC-TAS-04 (same 15 exceptions and 22 rules); no conflict UX. |
| G3 | Task field validation | **PARTLY (better)** | Task rules page now has title (create and update), due XOR on update, empty patch, `completed_at` only for done (with false states), the form submit guard (BR-TAS-22). Absent: "status cannot be cleared" (`modules/tasks/schemas.py:74-75`), `completed_at` offset rule (`:59-65`), default status. |
| G4 | Conflict handling | **PARTLY** | Stale and exhausted checks now on UC-TAS-04/05 (`modules/tasks/public.py:548-566`). 409 with `current_revision` absent (`modules/tasks/routes.py:48-55`); UI recovery absent (`web/tasks/task-form.tsx:117-176`, `web/tasks/task-list.tsx:226-247, 357-369`, `web/tasks/task-detail.tsx:158-200`, `web/goals/goal-form.tsx:95-131`). |
| G5 | Permissions | **STILL THERE (citation fixed)** | "Requires workspace write" now cites `modules/tasks/routes.py:122/159/180`, `modules/goals/routes.py:90/127/148/171`. Meaning still unexplained (owner role, 403 "Workspace owner required", admin read-only, module gate: `core/workspaces/dependencies.py:167-168, 243-244`, `modules/tasks/routes.py:29-30`, `web/tasks/task-list.tsx:184`). |
| G6 | Task state rules and side effects | **PARTLY** | Revision +1 now on delete (step 8); goal reconcile on update and delete. Update says "updates the task" without revision +1. done <-> `completed_at` only as "recalculates task completed at" and the false-state BR-TAS-54/59. `modules/tasks/public.py:515-522, 639`, `modules/tasks/models.py:48` |
| G7 | Goal lifecycle, manual progress, delete detaching, milestone toggle | **PARTLY** | Goal lifecycle now lists active (initial), completed, paused, cancelled. UC-GOA-02 Goal and F: goals mention detaching tasks; no step says linked tasks lose their goal and get revision +1 (`modules/tasks/public.py:968-994`). Manual progress and milestone toggle absent (`modules/goals/public.py:571-573, 710-714`; `web/goals/goal-detail.tsx:60-72, 307`). |
| G8 | Change password | **STILL THERE** | No current-password check (`core/auth/routes.py:670-671`), no "The current password is incorrect." (`locales/account.json:30`), no max 128, no success message (`:29`); confirmation match only as catch-all "Password.mismatch". |
| G9 | Login content | **STILL THERE** | Origin 403 absent (`core/auth/routes.py:311-312`); per-minute window, counters cleared on success (`:218-220`), omitted identifier = account 1 (`:352-358`), 503 busy (`:375-385`), session lifetime (`:411`) absent. Backoff still a success-path step 9. |
| G10 | Auth fragmentation | **STILL THERE** | Three auth capabilities (`cap-9056fbe1`, `cap-e4115d2f`, `cap-fc749882`); Google callback is now UC-ACC-03 inside **Account Deletion** (`fn-uc--UC-ACC-03.md`); about 35 auth rules remain in the catch-all. |

### Round-three new errors E1–E12

| # | Error | Status | Evidence |
|---|---|---|---|
| E1 | Current password 12-128 | **FIXED** | BR-AUT-06/08 "Reauthenticate password 1-128", BR-AUT-07 "Login password ≥ 1", F: auth bullets. (The login E7 / reauth exception remain under N2.) |
| E2 | "External client" actor on web-driven auth | **STILL THERE** | 7 of 10 rows in F: auth (AUT-01…07), UC-AUT-05 Actors and step 1, F: auth "External clients can confirm that their login session is still valid…". Web callers: `apps/web/src/app/(public)/login/page.tsx:278, 300`, `web/account/change-password-dialog.tsx:39`, `apps/web/src/core/session.ts:18`. The "external client can end all of a user's sessions" sentence is gone. |
| E3 | "AI-proposed" plan | **WORSE** | F: tasks, F: goals ("the AI suggests but the owner decides"), UC-TAS-01 Goal, `fn-overview.md`. `locales/taskGoal.json:48`, `modules/goals/tools.py:3` |
| E4 | Mark/Update copies | **STILL THERE (bodies better)** | `diff` of the two pages: only trigger, step wording and screen differ. |
| E5 | BR-GEN-123 | **WORSE** | Now BR-GOA-24 on 10 pages plus BR-TAS-51/54/59 (see N14). |
| E6 | UC-GOA-01 step 4 "tasks that do not exist yet" | **FIXED** | "does not link any tasks before it exists". `modules/goals/public.py:548-549` |
| E7 | Create task hedges | **STILL THERE** | Step 10, postcondition, "Side effects (conditional): Goal". |
| E8 | Accept plan "Side effects (conditional): Task" | **STILL THERE** | Goal effects (milestones appended, revision +1, manifest stored) still absent. `modules/goals/public.py:1089-1102` |
| E9 | "Requires get auth redis" | **FIXED** | UC-AUT-05 has no precondition; UC-AUT-10 "Requires account write". Origin is still not listed anywhere on the login page. |
| E10 | Goal title as "Milestone title" | **FIXED** | BR-GOA-06/08. |
| E11 | BR-AUT-29 "stored value is not found" | **FIXED** | Now BR-AUT-32 "when it is FALSE that the value was stored" (`core/auth/routes.py:756-764`). |
| E12 | BR-GOA-03 Inconsistency flag | **FIXED** | No flags on the goal rules page. |

### Round-three top-10 gaps

| # | Gap | Status | Evidence |
|---|---|---|---|
| 1 | Task status and completion | **PARTLY (one part worse)** | `completed_at` only for done now listed (with false states). Missing: done <-> `completed_at` invariant, list toggles only done/todo (the Task lifecycle now says Mark can set any state: worse), default `inbox` (API) vs `todo` (form), "status cannot be cleared". `modules/tasks/models.py:48`, `web/tasks/task-list.tsx:349`, `modules/tasks/schemas.py:20, 74-75`, `web/tasks/task-form.tsx:248` |
| 2 | Update/delete effects and conflict handling | **PARTLY** | Stale/exhausted/revision +1 (delete)/goal reconcile present. 409 + `current_revision` and UI recovery absent. |
| 3 | Permission meaning | **STILL THERE** | See G5. |
| 4 | Goal statuses, lifecycle, manual progress | **PARTLY** | Statuses listed; no transitions, no "status can be set freely in Update goal", manual progress absent. |
| 5 | Goal delete effects | **PARTLY** | Detach named; hard delete and task revision +1 not stated. `modules/goals/public.py:824-829` |
| 6 | Change password | **STILL THERE** | See G8. |
| 7 | Login | **STILL THERE** | See G9. |
| 8 | Accept plan outcome | **STILL THERE** | Replay `already_accepted` checked first (`modules/goals/public.py:1053-1064`) absent; goal effects absent; confirm dialog and receipt absent (`web/goals/proposal-review.tsx`). |
| 9 | Rule placement | **PARTLY (better)** | Catch-all 134 to 88 rules; task create/update payload rules now in BR-TAS. "Password.mismatch" (change password) and "DueInstantOffsetRequired" (task form) still only in the catch-all. |
| 10 | UI vocabulary | **STILL THERE** | API strings quoted; raw templates "Mark {title} {state}", "Expected revision {expected_revision} but task is at {task.revision}"; list views (`modules/tasks/public.py:687-711`) absent; UI messages "Could not save the task changes.", "This task changed elsewhere. Your draft is retained…" (`locales/taskGoal.json:16, 24`) absent. |

## E. New errors since round three (most damaging first)

| # | Page and statement | What the code says | Evidence |
|---|---|---|---|
| 1 | **Lifecycle: Task** "The status of Task can be set to any of the states above in: Mark task state, Update a task from the task form. Restrictions are listed under Rules That Depend on the State." | The list checkbox sends only `done` or `todo`; unticking a done task sets `todo`, not its previous state. The only listed restriction is BR-TAS-51 with invented states; the real invariant (done <-> `completed_at`, set to now on done, cleared otherwise) is missing. | `web/tasks/task-list.tsx:183-186, 348-349`, `modules/tasks/public.py:515-522`, `modules/tasks/models.py:48` |
| 2 | **Invented states "complete, completed"** in BR-TAS-51 ("states: complete, completed, done"), BR-TAS-54 ("completion time … for the states complete, completed, and done"), BR-TAS-59, BR-GOA-24 (goal "status evaluated against complete and completed"). On 12 pages including Lifecycle: Task and Lifecycle: Goal. | Task statuses are inbox/todo/in_progress/blocked/done/cancelled; only `done` sets `completed_at`. Goal statuses are active/completed/paused/cancelled; progress counts milestones with `completed` true, it does not evaluate goal status. "complete"/"incomplete" exist only as checkbox label words. | `modules/tasks/schemas.py:9`, `modules/tasks/public.py:438, 515-522, 628-629`, `modules/goals/schemas.py:12`, `modules/goals/public.py:296-302`, `locales/taskGoal.json:79-81` |
| 3 | **BR-TAS-26 (Delete task, task rules page)** "Rejected when no goal is linked and a live task is found by the lookup" | Inverted: rejected (404) when the goal link is null **and no** live task is found. | `modules/tasks/public.py:788-802` |
| 4 | **BR-GOA-19 (Update goal, goal rules page)** "Rejected with 'Historical task links must also be present…' when every ID in the allowed-deleted task list is included in the goal's task IDs" | Inverted: raised when the allowed-deleted set is **not** a subset. The caller passes `linked ∩ prior`, so it can never fire. | `modules/tasks/public.py:944-945`, `modules/goals/public.py:616-623` |
| 5 | **Unreachable lock/reconcile guards on Delete, Mark and Update**: "A task mutation may link at most two distinct goals", "Task progress reconciliation is bounded to two goals", "Linked task lookup requires at most 100 unique IDs", and on delete "Goal link is missing or foreign"; plus test rows TS-UC-TAS-03-03/04/08/09, 04-04/15/16, 05-04/15/16. | Update locks `{locator, requested}` after de-duplication (≤ 2 distinct); delete locks the task's own goal; reconcile calls the lookup with one ID; a task's goal always exists in its workspace (goal delete detaches tasks first). | `modules/tasks/public.py:377, 583-588, 803-805, 968-994`, `modules/goals/public.py:432, 497, 511-517` |
| 6 | **BR-TAS-60 (Delete task)** "A deleted task is excluded from all subsequent calculations." (cites the revision bump) | The goal milestone linked to the deleted task stays in the list and is counted as not completed, so deleting a done milestone task **lowers** goal progress. | `modules/goals/public.py:519-525`, `modules/tasks/public.py:920-928` |
| 7 | **Lifecycle: AccountDeletionOperation (phase)**: States = only "complete"; "changes to complete from any of its prior states"; "The record does not name the individual prior states". | Phases are queued → auxiliary → remote → graph → storage → shared → database → references → verify → complete, all named in code; complete only after verify reports `complete=True`. | `core/auth/deletion_cleanup.py:178, 201-238`, `core/auth/deletion_worker.py:54, 120-121`, `core/auth/deletion_routes.py:122` |
| 8 | **Lifecycle: AccountDeletionOperation (status)**: "can move from any state to running"; diagram `ANY --> running`, `ANY --> succeeded`. | `succeeded` is terminal (worker returns immediately; erasure authority excludes it); `succeeded` is reached only from `running`. | `core/auth/deletion_worker.py:85-86, 113-121, 53`, `core/auth/deletion_service.py:28` |
| 9 | **Lifecycle: Owner** "The records do not describe what triggers the return to active" | Bootstrap recovery re-activates **account 1 only**, from the fully erased tombstone, with a new password and workspace; other accounts are deleted, not disabled forever. | `core/auth/recovery.py:30-81`, `core/auth/deletion_worker.py:42-49` |
| 10 | **UC-TAS-05 exception** "rejected with 'title cannot be cleared' when the title is emptied" | The form blocks submit while the title is blank; an empty string would fail `min_length`, not this rule. The message is only for an explicit `null`. | `web/tasks/task-form.tsx:287, 321`, `modules/tasks/schemas.py:49, 72-73` |
| 11 | **UC-AUT-05 E2** "…or the global attempt limit is exceeded" (round three's E2 was correct) | Login has no global cap; only per-address (5/min) and per-account backoff. | `core/auth/routes.py:151-153, 168` |
| 12 | **F: tasks** "Task references may be up to 512 characters long"; "A single filter request may include at most 100 unique IDs". | 512 is the list **cursor**; 100 unique IDs is the task's linked `entity_ids` on create. A filter takes one `entity_id`. | `modules/tasks/schemas.py:39-40, 152, 160` |
| 13 | **BR-TAS-08 "Goal expected revision must be at least 1"** on Delete task and the task rules page (cites `modules/goals/schemas.py:76`). | It is the task's own `expected_revision` query parameter. | `modules/tasks/routes.py:183` |
| 14 | **F: goals** "Owners review each proposal before accepting it, so the AI suggests but the owner decides." (cites `deleteGoal`, `deleteTask`). | No AI producer in this flow (E3). | `locales/taskGoal.json:48`, `modules/goals/tools.py:3` |
| 15 | **Delete task Goal line** regressed to "The system updates Task." (round three: "hidden from live views, history kept", C). Same for Mark/Update ("The system updates Task.") and Update goal. | Classed V. | `modules/tasks/public.py:829-832` |

Checked and found correct (new in round four):
- **Update/Delete steps and effects.** Delete: found, revision match (`stale_revision`), exhausted, `deleted_at` = now UTC, revision +1, goal reconcile, "may update the Goal" (conditional is right here: only a milestone-linked task changes the goal). Mark/Update: link changed, stale (with message), exhausted, due XOR on merged values, active goal on re-link, entities, `completed_at` only for done, goal reconcile, conditional goal effect. `modules/tasks/public.py:548-566, 599-655, 795-846`.
- **"Requires …" preconditions.** All are the real dependency and now cite the route line (UC-TAS-02 `:122`, UC-TAS-03 `:180`, UC-TAS-04/05 `:159`, UC-GOA-01 `modules/goals/routes.py:90`, UC-GOA-03 `:127`, UC-TAS-01 `:171`, UC-AUT-10 `core/auth/routes.py:655`). Still unexplained.
- **Title-field labels.** Task title, goal title and milestone title are labelled correctly on every sampled page.
- **Create task E3/E5.** "Goal link is missing or foreign" (unknown goal ID) and "goal_id must identify an active goal" (existing non-active goal) are both reachable from the form's free-text goal field, in that order. `modules/goals/public.py:449-450, 420-421`, `modules/tasks/public.py:459-464`.

## F. Structure checks requested

### Exceptions marked "(only when …)"

- 25 occurrences across 14 files. On the sampled task pages they are all `(only when \`idempotency_key is not None\`)` (UC-TAS-02 steps 5-6, E9-E10, BR-TAS-23/36, tests 02-10/11).
- The qualifier is raw code, and on Create task it is never true: `create_task` never passes an idempotency key (`modules/tasks/public.py:462-464`). Only accept-plan passes one (`modules/goals/public.py:978`). A tester reading "(only when …)" cannot tell how to make it true; the honest statement is "not reachable from this use case".
- Auth pages use the same mechanism with raw conditions: BR-AUT-11 `(only when \`body.purpose in {"login", "invitation"}\`)`, BR-AUT-29/31 `(only when \`body.purpose in {...} and body.purpose == "invitation"\`)`. These are true but unreadable for a BA.

### Actors

- Task and goal use cases: still "User (not determined)" everywhere (13 pages).
- Auth: "External client" on 7 web-driven use cases (E2), on UC-AUT-05 step 1, on `fn-feature--cap-9056fbe1` (setup) and on the account-deletion pages (UC-ACC-02 "An external client can read the progress…"; the UI reads it, `web/account/deletion-api.ts`). UC-AUT-10 change password is the only auth use case with a user actor.

### Lifecycle pages

| Page | States | Initial state | Free-assignment sentence | Rules that depend on the state |
|---|---|---|---|---|
| Task | 6 states, correct (`modules/tasks/schemas.py:9`) | "inbox (initial)": right for the API (`modules/tasks/schemas.py:20`, `modules/tasks/models.py:91`); the form creates `todo` (`web/tasks/task-form.tsx:248`), not said | **Wrong for Mark task state** (done/todo only) | Only BR-TAS-51, with invented states. Missing: done <-> `completed_at`, delete keeps status, views by status, "status cannot be cleared" |
| Goal | 4 states, correct (`modules/goals/schemas.py:12`) | "active (initial)": right (`:39`) | **Absent**: no change section, though Update goal sets any status freely (`modules/goals/public.py:701-703`) | BR-GOA-22 (right), BR-TAS-52 (right), BR-GOA-24 (wrong). Missing: task links require an active goal (BR-TAS-24, `modules/goals/public.py:412-421`) |
| Owner | active, disabled, correct (`core/auth/models.py:30`) | active, right | "disabled → active" right; "trigger not described" wrong (E9 new) | Correct rules. Missing: only account 1 can return to active |
| Deletion phase | Only "complete" (**wrong**) | Diagram says queued, list does not | "any → complete" wrong | BR-ACC-35 (internal guard) |
| Deletion status | 4 states, correct (`core/auth/deletion_models.py:20`) | queued, right (`:35`) | "any → running/succeeded" wrong; queued/running → failed right | Only BR-ACC-35. Missing: failed retries after 1 minute (`core/auth/deletion_worker.py:151`), succeeded receipts expire after 7 days (`:57`, `:174-183`), status readable by receipt (`core/auth/deletion_routes.py:136-156`) |

### Rules that sit in a feature's rules page but belong elsewhere

- **Goal rules page** (`fn-rules--cap-3f0d8680.md`): BR-GOA-23 and BR-GOA-24 describe task operations (delete/mark/update/create task) and sit on Create task, Delete task, Mark and Update; BR-GOA-05 "Proposal tasks must pass its custom check" is the accept-plan client check (`web/goals/proposal-review.tsx:303-309`), and accept plan is UC-TAS-01 in the task feature.
- **Task rules page** (`fn-rules--cap-81273fd8.md`): BR-TAS-08 "Goal expected revision" (goal label on a task rule); BR-TAS-29/30/50 and BR-GEN-56 are internals of the goal module's lock and reconcile helpers, presented as task rules.
- **Feature pages:** F: goals lists Task detail, Task form and Task list as its screens and talks about editing tasks; F: tasks contains accept-plan. The two feature names ("Owner task and goal management" / "Owner goal and task management") are now nearly identical.
- **Auth:** the Google callback (UC-ACC-03, `core/auth/routes.py:1031`) sits in Account Deletion and Erasure.
- **Catch-all** still holds feature rules: "Password.mismatch" (change password, `web/account/change-password-dialog.tsx:72`), "DueInstantOffsetRequired" (task form), "Current password 1-1024" and "Type DELETE" (account deletion), BR-GEN-33 "title cannot be cleared" (task and goal update), about 35 auth rules. The task create/update payload rules (due XOR, `completed_at`, 2-goal cap) have moved out to BR-TAS.

## G. Usefulness (separate from correctness)

Question: could a tester (a) understand what the use case does and (b) write acceptance tests from the page alone, without opening the code?

| Page | (a) | (b) | What is missing or misleading |
|---|---|---|---|
| UC-TAS-02 Create task | Yes | **Partly** | Testable: due XOR, `due_at` offset, entities, unknown goal ("Goal link is missing or foreign"), inactive goal, title 1-500, description ≤ 10000. Not testable: 6 of 10 exceptions (E2, E6-E10) cannot be triggered from the form. Missing: default status (API `inbox`, form `todo`); done → `completed_at` = now (stated with invented states); the client-side submit guard (BR-TAS-22) is on the rules page but not linked here; 201/422/403 outcomes; the UI shows "Could not save the task changes." (`locales/taskGoal.json:24`), not the API strings. "May update the goal" invites a test for something that practically never happens on create. |
| UC-TAS-05 Update task (form) | Yes, mostly | **Partly (better than "No")** | Now testable: stale revision (with message), exhausted, due XOR, active goal on re-link, entities, `completed_at` only for done, goal progress effect. Missing: the conflict UI ("This task changed elsewhere. Your draft is retained…", "Load current task", "Keep my draft and use current revision {revision}": `locales/taskGoal.json:16, 84, 156`, `web/tasks/task-form.tsx:117-176`); revision +1; moving a task between goals reconciles both goals; leaving done clears `completed_at`. Misleading: the empty-patch error cannot occur (the form sends every field); "title emptied" is blocked client-side; 4 of 15 exceptions are unreachable; the rules list is identical to Mark task state. |
| UC-TAS-03 Delete task | Yes | **Partly** | Now testable: soft delete, `deleted_at`, revision +1, stale revision, exhausted, conditional goal progress change. Missing: the confirm dialog bound to id + revision (`web/tasks/task-detail.tsx:209-259`); 404/409 codes and the 409 retry panel (`:158-200`); "Linked goal progress will be refreshed" (`locales/taskGoal.json:113`). Misleading: BR-TAS-26 is inverted; BR-TAS-60 says a deleted task drops out of calculations, while its milestone keeps counting as incomplete; 4 of 9 exceptions are unreachable. |
| UC-AUT-10 Change password | Yes | **Mostly (unchanged)** | Missing: the current-password check and its error (403, "The current password is incorrect.", `core/auth/routes.py:670-671`, `locales/account.json:30`); the confirmation-match and submit-enable rule (`web/account/change-password-dialog.tsx:71-73`); max 128; success text "Password changed. Other sessions were signed out." (`locales/account.json:29`); 429 text "Too many attempts. Wait a minute and try again." (`:31`). Misleading: "Invalid email identifier" exception (no email on this form). |

Blockers common to all pages: undetermined actors; API messages instead of UI messages; raw templates and code conditions; unreachable internal guards presented as user-facing exceptions; test pages whose expected results are "the postconditions hold" or "; no data changed".

## H. The 10 most important remaining gaps

1. **Task status and completion.** done <-> `completed_at` invariant; list toggles only done/todo; default `inbox` vs form `todo`; status cannot be cleared; remove the invented "complete/completed" states. `modules/tasks/models.py:48`, `modules/tasks/public.py:438, 515-522`, `web/tasks/task-list.tsx:349`, `modules/tasks/schemas.py:20, 74-75`, `web/tasks/task-form.tsx:248`
2. **Unreachable guards presented as exceptions.** Drop or mark as internal: 2-goal lock, 2-goal reconcile, 100-ID lookup, idempotency scope, occupied ID, "Goal link is missing or foreign" on delete. These are now the largest single source of W (22 statements). `modules/tasks/public.py:377, 410-426, 583-588, 803-805`, `modules/goals/public.py:432, 497, 511-517`
3. **Conflict handling end to end.** 409 with `current_revision`; the task form, task list, task detail and goal form recovery panels. `modules/tasks/routes.py:48-55`, `web/tasks/task-form.tsx:117-176`, `web/tasks/task-list.tsx:226-247`, `web/tasks/task-detail.tsx:158-200`, `web/goals/goal-form.tsx:95-131`
4. **Permission meaning.** Owner role, 403 "Workspace owner required", instance admin read-only (UI controls disabled), module gate. `core/workspaces/dependencies.py:158-168, 228-245`, `modules/tasks/routes.py:29-30`, `web/tasks/task-list.tsx:184`
5. **Goal lifecycle and progress.** Status set freely by Update goal; task links need an active goal; manual vs automatic progress; goal delete detaches tasks with revision +1 and hard-deletes the goal; a deleted milestone task counts as incomplete. `modules/goals/public.py:519-525, 571-573, 701-714, 824-829`, `modules/tasks/public.py:968-994`
6. **Change password.** Current-password check and message, confirmation match, max 128, success and 429 messages. `core/auth/routes.py:666-695`, `web/account/change-password-dialog.tsx:49-73`, `locales/account.json:27-31`
7. **Login.** Origin 403; per-address only (no global cap); backoff 2^(n-3) s capped at 900 s on failure only; counters cleared on success; omitted identifier signs in account 1; 503 busy; session lifetime; remove "Password must contain 12 to 128". `core/auth/routes.py:148-231, 311-332, 352-385, 411`
8. **Accept plan outcome.** Replay checked first (`already_accepted`); milestones appended, progress, revision +1, manifest stored; confirm dialog and receipt. `modules/goals/public.py:1053-1102`, `web/goals/proposal-review.tsx`
9. **Lifecycle pages for account deletion.** Real phase sequence, terminal `succeeded`, retry after failure, receipt expiry, status by receipt. `core/auth/deletion_cleanup.py:201-238`, `core/auth/deletion_worker.py:85-153, 166-202`, `core/auth/deletion_routes.py:136-156`
10. **Actors and UI vocabulary.** Replace "User (not determined)" and "External client" on web-driven use cases with the owner; quote UI messages; replace raw templates ("Mark {title} {state}", "Expected revision {expected_revision}…") and raw code conditions; list views (inbox/today/upcoming/blocked/completed/all, default timezone Asia/Ho_Chi_Minh). `modules/tasks/public.py:687-711`, `modules/tasks/schemas.py:158`, `locales/taskGoal.json`

---

## A. Detail: task pages

### A1. F: Owner task and goal management (`fn-feature--cap-81273fd8.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Owners list, filter, create, edit, complete, delete tasks | C | `modules/tasks/routes.py:63-195` | NEAR |
| 5 | Create, form update, mark, delete are "distinct actions" | V | Mark and form update are the same PATCH | NEAR |
| 5 | "An **AI-proposed** plan can be accepted…" | **U** | E3 | NEAR |
| 5 | Each edit states its revision; conflicts detected | C | `modules/tasks/public.py:548-566` | WRONG |
| 5 | Goal edits require revision ≥ 1 | C | `modules/goals/schemas.py:76` | OK |
| 5 | "Task references may be up to 512 characters" | W | cursor (new #12) | OK |
| 5 | Descriptions ≤ 10000 | C | | OK |
| 5 | "Due dates must include a timezone offset" | V | only `due_at`, not `due_date` | OK |
| 5 | "Date-based filters must also include an offset" | V | only instant filters | OK |
| 5 | "A single filter request may include at most 100 unique IDs" | W | `TaskCreate.entity_ids` (new #12) | OK |
| 5 | "Together these let owners plan, track…" | V | | NEAR |
| 9 | Who uses: User | V | | NONE |
| 15-20 | 6 use-case rows | C x6 | | OK x6 |
| 29-31 | UC-TAS-06 Goal "not stated", Actors, Trigger | V x3 | | NEAR x2, WRONG |
| 36 | Requires workspace observer read | C | `modules/tasks/routes.py:66, 140` | OK |
| 40 | Step 1 "['Review current task', 'fetch tasks']" | W | N15d | WRONG |
| 41, 43 | Offset rule; IANA timezone | C x2 | | OK x2 |
| 42, 44 | "validates the request"; "checks a condition" | V x2 | | OK x2 |
| 48 | Shows "instant filters must include a timezone offset" | W | "Invalid task filters" (`modules/tasks/routes.py:99-107`) | OK |
| 49 | Shows IANA message | C | `modules/tasks/routes.py:56-60` | OK |
| 50 | "(task missing)" | V | | OK |
| 54-64 | BR-TAS-01, 04, 11, 15, 17, 41, 49 | C x7 | BR-TAS-41 cites update/delete lines | OK x6, NEAR |
| 56, 58, 59 | BR-TAS-05, 12 duplicates; BR-TAS-13 "has a value limit" | V x3 | | OK x3 |
| 63 | BR-TAS-48 message | W | as line 48 | OK |
| 68 | Screen Task list | C | | OK |
| 80-81 | Screens table x2 | C x2 | | NONE, OK |
| 85 | Data Task | C | | OK |
| **Totals** | **45** | **C 25, W 5, U 1, V 14** | | **OK 33, NEAR 7, WRONG 3, NONE 2** |

### A2. R: Owner task and goal management (`fn-rules--cap-81273fd8.md`, 60 rules, no flags)

| Rule | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-TAS-01, 02, 03, 04, 06, 07, 11, 15, 17, 18, 19, 22, 24, 25, 27, 28, 31, 35, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 49, 52, 58 | C x32 | Cited lines verified. 18/19 task title (N13 fixed); 22 form submit guard (`web/tasks/task-form.tsx:287`); 52 goal_inactive on accept (reachable, `modules/goals/public.py:1016-1019`) | OK x32 |
| BR-TAS-05, 12, 14, 20, 21, 36 | V x6 | duplicates | OK x6 |
| BR-TAS-08 "Goal expected revision ≥ 1" | V | task revision, goal label (new #13) | NEAR |
| BR-TAS-09, 13, 16 "has a value limit" | V x3 | values not given | OK x3 |
| BR-TAS-10, 23 | V x2 | idempotency scope / occupied: internal accept-plan guards | OK x2 |
| BR-TAS-29, 30, 33 | V x3 | internal bounds | OK x3 |
| BR-TAS-32 "…or any further check in the same condition holds" | V | | OK |
| BR-TAS-50 "set of **task** IDs … differs from the requested goal IDs" | V | garbled (goal rows) | OK |
| BR-TAS-53 "any state → datetime.now(UTC)" | V | | OK |
| BR-TAS-55, 56, 57 "No business calculation is specified" | V x3 | empty statements | NEAR x3 |
| BR-TAS-26 | W | inverted (new #3) | OK |
| BR-TAS-34 "locator is missing and the session lookup returns no value" | W | N11 (same text as round three BR-TAS-27) | OK |
| BR-TAS-48 | W | N15b | OK |
| BR-TAS-51, 54, 59 | W x3 | invented states (new #2) | OK x3 |
| BR-TAS-60 | W | new #6; cites the revision bump | WRONG |
| **Totals** | **60: C 32, W 7, U 0, V 21** | | **OK 55, NEAR 4, WRONG 1** |

### A3. UC-TAS-02 Create task (`fn-uc--UC-TAS-02.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8, 9 | Goal "The system creates Task."; Actors | V x2 | | NEAR x2 |
| 10, 20 | Trigger and step 1: submits Task form | C x2 | `web/tasks/task-form.tsx:284-288` | WRONG x2 |
| 11 | "Side effects (conditional): Goal" | W | E7 (round three) | WRONG |
| 16 | Requires workspace write | C | `modules/tasks/routes.py:122` | OK |
| 21 | Due XOR | C | | OK |
| 22 | `due_at` offset; ≤ 100 unique entities | C | entities `:39-40` not cited in the step | NEAR |
| 23 | Reads the linked goal | C | when `goal_id` set (`modules/tasks/public.py:459-461`) | OK |
| 24, 25 | Idempotency scope; occupied ID "(when a key is supplied)" | V x2 | never on this route | OK x2 |
| 26 | Calculates completion time | C | now when done, else null (`:438`) | OK |
| 27 | Creates the record | C | | OK |
| 28 | Recalculates goal progress | C | when `goal_id` set (`:465-474`) | OK |
| 29 | "may update the goal" | W | E7 | OK |
| 33, 35, 36, 37 | E1 XOR; E3 missing/foreign goal; E4 entities; E5 inactive goal | C x4 | `modules/goals/public.py:449-450, 420-421`, `modules/tasks/public.py:364-365` | OK x4 |
| 34, 38, 39, 40 | E2 > 2 goals; E6 reconcile 2 goals; E7 > 100 IDs; E8 goal revision exhausted | W x4 | unreachable on create (N1) | OK x4 |
| 41, 42 | E9, E10 "(only when `idempotency_key is not None`)" | V x2 | | OK x2 |
| 46 | Post: record created | C | | OK |
| 47 | Post: "may update the goal" | W | | OK |
| 51, 55, 56, 57, 60, 63, 68 | BR-GEN-49, BR-TAS-02, 03, 06, 18, 24, 39 | C x7 | | OK x7 |
| 52, 58, 64, 65, 66 | BR-GEN-56, BR-TAS-10, 25, 29, 30 | W x5 | unqualified, cannot run on this path | OK x5 |
| 53 | BR-GOA-23 "applies a calculation with no further details" | V | | OK |
| 54 | BR-GOA-24 | W | new #2 | OK |
| 59, 61, 62, 67 | BR-TAS-14, 20 duplicates; BR-TAS-23, 36 qualified | V x4 | | OK x4 |
| 69 | BR-TAS-50 (garbled) | V | | OK |
| 70 | BR-TAS-54 | W | new #2 | OK |
| 74 | Screen Task form | C | | WRONG |
| **Totals** | **48** | **C 22, W 14, U 0, V 12** | | **OK 41, NEAR 3, WRONG 4** |

### A4. UC-TAS-03 Delete task (`fn-uc--UC-TAS-03.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8, 9 | Goal "The system updates Task." (regressed, new #15); Actors | V x2 | | NEAR x2 |
| 10, 20 | Trigger and step 1 "Delete task" on Task detail | C x2 | `web/tasks/task-detail.tsx:107-108`; confirm dialog skipped | WRONG x2 |
| 11 | "Side effects (conditional): Goal" | C | milestone-linked tasks change the goal (`modules/tasks/public.py:833-846`) | WRONG |
| 16 | Requires workspace write | C | `modules/tasks/routes.py:180` | OK |
| 21 | "checks the goal identifier and task identifier…" | V | N11 wording gone | OK |
| 22-28 | Reads linked goal; live; revision (`stale_revision`); marks deleted; `deleted_at` = now; reconcile + revision +1; may update goal | C x7 | `modules/tasks/public.py:803-846` | OK x7 |
| 32, 35, 37, 40 | E1 missing; E4 missing; E6 task exhausted; E9 goal revision exhausted (reachable via milestone flip) | C x4 | | OK x4 |
| 33, 34, 38, 39 | E2 > 2 goals; E3 goal missing/foreign; E7 reconcile 2; E8 > 100 IDs | W x4 | new #5 | OK x4 |
| 36 | E5 "(task conflict)" | V | | OK |
| 44-46 | Post x3 | C x3 | | OK x3 |
| 53, 55, 59, 60, 61 | BR-TAS-07, 25, 41, 45, 46 | C x5 | | OK x5 |
| 50, 52, 56, 57, 58, 62 | BR-GEN-56, BR-GOA-24, BR-TAS-26 (inverted), 29, 30, 50 | W x6 | | OK x6 |
| 64 | BR-TAS-60 | W | new #6 | WRONG |
| 51, 54, 63 | BR-GOA-23; BR-TAS-08 "Goal expected revision"; BR-TAS-53 | V x3 | | OK, NEAR, OK |
| 68 | Screen Task detail | C | | WRONG |
| **Totals** | **42** | **C 24, W 11, U 0, V 7** | | **OK 34, NEAR 3, WRONG 5** |

### A5. UC-TAS-04 Mark task state (`fn-uc--UC-TAS-04.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8, 9 | Goal "The system updates Task."; Actors | V x2 | | NEAR x2 |
| 10, 22 | Trigger and step 1 "Mark {title} {state}" | V x2 | raw template (`locales/taskGoal.json:79`) | WRONG x2 |
| 11 | "Side effects (conditional): Goal" | C | done/todo on a milestone task changes the goal | WRONG |
| 14 | Note "+1 more in the rule catalogue" | V | | NEAR |
| 18 | Requires workspace write | C | `modules/tasks/routes.py:159` | OK |
| 23, 25-31 | Non-empty patch; reads goal; task exists; due XOR; `completed_at` recalculated; updates task; goal progress; may update goal | C x8 | `modules/tasks/public.py:578-655` | OK x8 |
| 24 | "checks the incoming request" | V | | OK |
| 35-36, 38-47 | E1 empty; E2 missing; E4 goal missing/foreign (endpoint, re-link); E5 missing; E6 link changed; E7 stale; E8 exhausted; E9 due XOR; E10 active goal; E11 entities; E12 title cleared; E13 `completed_at` | C x12 | E12 cites the dead `public.py:626-627`; the schema check fires first (`modules/tasks/schemas.py:72-73`) | OK x11, NEAR |
| 37, 48, 49 | E3 > 2 goals; E14 reconcile 2; E15 > 100 IDs | W x3 | new #5 | OK x3 |
| 53, 54 | Post x2 | C x2 | | OK x2 |
| 58, 59, 64, 66, 67, 71-76 | BR-GEN-33, 49, BR-TAS-19, 24, 25, 35, 40, 41, 43, 44, 46 | C x11 | BR-GEN-33 cites goal and dead task lines | OK x10, NEAR |
| 60, 62, 68, 69, 70, 78, 79 | BR-GEN-56, BR-GOA-24, BR-TAS-29, 30, 34, 51, 59 | W x7 | | OK x7 |
| 61, 63, 65, 77 | BR-GOA-23; BR-TAS-09; 21 duplicate; 50 garbled | V x4 | | OK x4 |
| 83 | Screen Task list | C | | OK |
| **Totals** | **56** | **C 36, W 10, U 0, V 10** | | **OK 48, NEAR 5, WRONG 3** |

### A6. UC-TAS-05 Update a task from the task form (`fn-uc--UC-TAS-05.md`)

Same body as A5 (only trigger, step 1, wording and screen differ). Differences in classing:

| Line | Statement (short) | Class | Cite |
|---|---|---|---|
| 10, 22 | Trigger and step 1 submits Task form | C x2 | WRONG x2 |
| 40, 43 | Link changed (no message); due XOR (paraphrased) | C x2 | OK x2 |
| 46 | "rejected with 'title cannot be cleared' when the title is emptied" | **W** (new #10) | NEAR |
| 48 | "rejected when the progress recalculation would involve more than two goals" | W | OK |
| 83 | Screen Task form | C | WRONG |
| **Totals** | **56: C 37, W 11, U 0, V 8** | **OK 47, NEAR 5, WRONG 4** |

### A7. Test scenarios: Owner task and goal management (`fn-tests--cap-81273fd8.md`, 70 rows x 2 = 140)

| Rows | Class | Evidence / note | Cite |
|---|---|---|---|
| 6 main-flow cells "the postconditions hold"; 8 cells "; no data changed" with no message (03-02, 03-05, 03-06, 04-03, 04-06, 05-03, 05-06, 01-03) | V x14 | | NEAR x14 |
| 01-05 manifest > 100 | V | invariant | NEAR |
| 02-10, 02-11 idempotency "(only when …)" | V x2 | | NEAR x2 |
| Cells with a correct, reachable message: 03-07, 03-10; 04-02, 04-05, 04-07…04-14; 05-02, 05-05, 05-07…05-14; 01-02, 01-04, 01-06…01-14; 02-02, 02-04, 02-05, 02-06 | C x37 | | NEAR x37 |
| 03-03, 03-04, 03-08, 03-09; 04-04, 04-15, 04-16; 05-04, 05-15, 05-16; 02-03, 02-07, 02-08, 02-09 | W x14 | unreachable guards (N1, new #5) | NEAR x14 |
| 01-15 "due_date and due_at are mutually exclusive" | W | N15c (`modules/goals/schemas.py:194-195`) | NEAR |
| 01-16 "goal_id must identify an active goal" | W | goal status checked first (`modules/goals/public.py:1016-1019`) | NEAR |
| Coverage "—" although tests exist: 02-01, 02-02 (`tests/unit/modules/tasks/test_schemas.py:28, 57`), 04-02/05-02 (`:96`), 04-10/05-10 (`:113`), 04-13/05-13 (`:103`), 01-02 (`tests/unit/modules/goals/test_schemas.py:136`), 01-15 (`:149`), 06-01 (`tests/unit/modules/tasks/test_scope.py:65`) | W x11 | | NONE x11 |
| Other 59 coverage cells "—" | C x59 | no service-level tests for these | NONE x59 |
| **Totals** | **140: C 96, W 27, U 0, V 17** | | **NEAR 70, NONE 70** |

Still no scenario for status/completion, list views, permissions, the 409 recovery UI, or the delete confirm dialog.

## B. Detail: goal pages

### B1. F: Owner goal and task management (`fn-feature--cap-3f0d8680.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Owners create, list, view, edit, delete goals and tasks | C | | NEAR |
| 5 | Goals created with milestones and linked items; goals can be updated | C | | NEAR |
| 5 | Task edits check revision conflicts | C | | NONE |
| 5 | "Owners review each proposal … the **AI** suggests" | **U** | new #14 | WRONG |
| 5 | "Proposed tasks must pass a custom check" | V | `web/goals/proposal-review.tsx:303-309` | OK |
| 5 | Delete confirms existence and revision, detaches linked tasks | C | `modules/goals/public.py:806-829` (G7 partly) | WRONG |
| 5 | Goal title 1-500 (E10 fixed) | C | `modules/goals/schemas.py:33` | OK |
| 5 | Milestone titles ≤ 500, ≤ 100 milestones | C | | OK |
| 5 | Progress 0-100 | C | | OK |
| 9 | Who uses: User | V | | NONE |
| 15-17, 19 | Rows GOA-02, 03, 01, 04 | C x4 | | OK x4 |
| 18 | Row GOA-05 "View/Search Goal" | V | it is the 409 "Load current goal" | OK |
| 28-30, 39 | UC-GOA-05 Goal, Actors, Trigger, step 1 | V x4 | cites `web/goals/goal-form.tsx:424` (the "editing revision" line) | NEAR x2, WRONG x2 |
| 35 | Requires workspace observer read | C | `modules/goals/routes.py:108` | OK |
| 40, 42 | "checks a condition"; lookup ≤ 100 | V x2 | | OK x2 |
| 41, 46, 52 | Recalculates progress; goal missing; BR-GOA-12 | C x3 | | OK x3 |
| 47 | Shows "Linked task lookup…" | W | unreachable | OK |
| 51 | BR-GEN-56 | V | invariant | OK |
| 53 | BR-GOA-24 | W | | OK |
| 57 | Screen "Action refresh current goal" | V | | WRONG |
| 72, 73 | UC-GOA-04 Goal, Actors | V x2 | | NEAR x2 |
| 74, 83, 98 | Trigger, step 1, screen Goal list | C x3 | | WRONG x3 |
| 79, 84 | Requires observer read; recalculates progress | C x2 | | OK x2 |
| 85, 93 | Lookup step; BR-GEN-56 | V x2 | | OK x2 |
| 89, 94 | Lookup message; BR-GOA-24 | W x2 | | OK x2 |
| 110-115 | Screens table (5 C, 1 V) | C x5, V | | OK (Task list), NONE x5 |
| 119-120 | Data Goal, Task | C x2 | | OK x2 |
| **Totals** | **48** | **C 27, W 4, U 1, V 16** | | **OK 27, NEAR 6, WRONG 8, NONE 7** |

### B2. R: Owner goal and task management (`fn-rules--cap-3f0d8680.md`, 25 rules, no flags)

| Rule | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-GOA-01, 02, 04, 06, 07, 09, 10, 11, 12, 13, 14, 15, 16, 17, 20, 21, 25 | C x17 | verified; 04 gives 0-100 and has no false flag (E12 fixed) | OK x17 |
| BR-GOA-22 status cannot be cleared | C | schema fires first (`modules/goals/schemas.py:86-87`) | NEAR |
| BR-GOA-03, 08 | V x2 | duplicates | OK x2 |
| BR-GOA-05 "Proposal tasks must pass its custom check" | V | | OK |
| BR-GOA-23 | V | | OK |
| BR-GOA-18 "> 100 or contain duplicate values" | W | N10 | OK |
| BR-GOA-19 | W | inverted (new #4) | OK |
| BR-GOA-24 | W | new #2 | OK |
| **Totals** | **25: C 18, W 3, U 0, V 4** | | **OK 24, NEAR 1** |

### B3. UC-GOA-01 Create goal (`fn-uc--UC-GOA-01.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal | C | | NEAR |
| 9 | Actors | V | | NEAR |
| 10 | Trigger "Create goal" on "the screen" | C | `web/goals/goal-form.tsx:320` | WRONG |
| 15 | Requires workspace write | C | `modules/goals/routes.py:90` | OK |
| 19 | Step 1 | C | | NEAR |
| 20, 22-25 | Unique milestone IDs; no task links (E6 fixed); ≤ 100 references; creates; progress | C x5 | progress only when not manual (`modules/goals/public.py:571-573`) | OK x5 |
| 21 | "checks that the goal request is valid" | V | | OK |
| 29-32 | E1-E4 | C x4 | | OK x4 |
| 36 | Post | C | | OK |
| 40-47 | BR-GEN-49, BR-GOA-03, 04, 06, 09, 16, 17 | C x7 | | OK x7 |
| 44 | BR-GOA-08 duplicate | V | | OK |
| 48 | BR-GOA-24 | W | | OK |
| **Totals** | **25: C 21, W 1, U 0, V 3** | | | **OK 21, NEAR 3, WRONG 1** |

Not shown: description/outcome ≤ 10000, duplicate `entity_ids`, default status active, manual progress, 403, "Could not save the goal changes." (`locales/taskGoal.json:41`).

### B4. UC-GOA-03 Update goal (`fn-uc--UC-GOA-03.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8, 9 | Goal "The system updates Goal."; Actors | V x2 | round three's Goal line was a real sentence | NEAR x2 |
| 10, 19 | Trigger and step 1 "Edit goal" on Goal detail | C x2 | `web/goals/goal-detail.tsx:225` | WRONG x2 |
| 15 | Requires workspace write | C | `modules/goals/routes.py:127` | OK |
| 20, 22-25 | Empty patch; stale; exhausted; progress; save | C x5 | progress only when not manual (`modules/goals/public.py:710-714`) | OK x5 |
| 21 | "checks that the update request is valid" | V | | OK |
| 29, 30, 33, 37, 39, 40 | E1 empty; E2 missing; title; tombstone links; 100 references; entities | C x6 | title cites dead `public.py:669-670`; schema fires first | OK x5, NEAR |
| 34 | E status cannot be cleared | C | same | NEAR |
| 31, 32 | "(goal conflict)" x2 | V x2 | messages dropped since round three | OK x2 |
| 35 | "… or with duplicate tasks" | W | N10 | OK |
| 36, 38 | Historical links; lookup ≤ 100 | V x2 | invariants | OK x2 |
| 44 | Post | C | | OK |
| 48, 49, 52, 53, 54, 57, 58, 59, 62 | BR-GEN-33, 49, BR-GOA-11, 14, 15, 20, 21, 22, BR-TAS-08 | C x9 | BR-GEN-33, 22, TAS-08 NEAR | OK x6, NEAR x3 |
| 50, 51, 60 | BR-GEN-56, 72, BR-GOA-23 | V x3 | | OK x3 |
| 55, 56, 61 | BR-GOA-18, 19, 24 | W x3 | | OK x3 |
| 66 | Screen Goal detail | C | | WRONG |
| **Totals** | **40: C 26, W 4, U 0, V 10** | | | **OK 30, NEAR 7, WRONG 3** |

Not shown: the 409 UX ("This goal changed elsewhere. Your draft is retained…", "Load current goal": `locales/taskGoal.json:34`, `web/goals/goal-form.tsx:95-131`), `manual_progress`, duplicate `entity_ids`, revision +1 (`modules/goals/public.py:715`), linked milestones take their task's completion (`:631-633`).

### B5. UC-TAS-01 Accept proposed plan as tasks (`fn-uc--UC-TAS-01.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal "Turn an **AI-proposed** plan into tasks…" | U | E3 | NEAR |
| 9, 14 | Actors; "+2 more" note | V x2 | | NEAR x2 |
| 10, 22 | Trigger and step 1 "Accept plan" on Proposal review | C x2 | confirm dialog skipped | WRONG x2 |
| 11 | "Side effects (conditional): Task" | V | E8 | WRONG |
| 18 | Requires workspace write | C | `modules/goals/routes.py:171` | OK |
| 23, 25, 26, 28, 29, 30 | Proposal offset; goal exists; ≤ 100 entities; completed_at; creates tasks; progress | C x6 | | OK x6 |
| 24 | "checks the incoming accept request" | V | | OK |
| 27 | Due offset and ≤ 100 entity IDs (task level) | C | cites description line | NEAR |
| 34-36, 38-46 | Offset; missing; different content; inactive; stale; exhausted; 1000; 100 refs; task_index; milestone ID; 100 entities; canonical | C x12 | | OK x12 |
| 47 | Due date and timestamp mutually exclusive (paraphrased) | C | right meaning; cites `modules/tasks/schemas.py:37-38`, real check `modules/goals/schemas.py:194-195` | WRONG |
| 37 | Manifest > 100 | V | invariant | OK |
| 48 | Active-goal message | V | unreachable (status checked first) | OK |
| 52 | Post: creates tasks | C | incomplete (E8) | OK |
| 56-82 | BR-GEN-49, BR-TAS-02, 03, 06, 18, 25, 27, 28, 31, 37, 38, 42, 47, 52 | C x14 | | OK x14 |
| 56-82 | BR-GEN-72, BR-TAS-10, 14, 16, 20, 23, 24, 32, 33, 36 | V x10 | duplicates, internal guards | OK x10 |
| 58, 78, 82 | BR-GOA-24, BR-TAS-39 (N15c), BR-TAS-54 | W x3 | | OK x3 |
| 86 | Screen | C | | WRONG |
| 94 | Open question "+2 more" | V | | NEAR |
| **Totals** | **60: C 39, W 3, U 1, V 17** | | | **OK 50, NEAR 5, WRONG 5** |

Not shown: replay `already_accepted` checked first (`modules/goals/public.py:1053-1064`), the goal effects (`:1089-1102`), the confirm dialog and receipt, `proposal.conflict` UI text (`locales/taskGoal.json:52`).

## C2. Detail: auth pages

### C2.1 F: Account authentication and session management (`fn-feature--cap-fc749882.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Password or Google sign-in; manages session lifetime | C | `core/auth/routes.py:294, 411` | NONE |
| 5 | View sessions, end one, end all others | C | API only, no web caller | NEAR |
| 5 | Ending another session blocked if invalid, current or missing | C | `core/auth/routes.py:1264-1276` | NEAR |
| 5 | Sign-out ends the current session after verification | C | | OK |
| 5 | Password change ends all sessions and issues a new one | C | | NEAR |
| 5 | Reauthenticate for sensitive actions | C | | NONE |
| 5 | Check and change the Google link | C | cites change-password dialog and revoke | WRONG |
| 5 | Unlink only while another method remains | C | omits recent reauth (`:1142`) | NEAR |
| 5 | Google start "passes all required checks" | V | | OK |
| 5 | "**External clients** can confirm their login session … and receive a CSRF token" | W | E2 (`apps/web/src/core/session.ts:18`) | OK |
| 5 | "They can also check Google sign-in status as long as the session is still valid" | W | web-called; anonymous allowed (`core/auth/routes.py:617-627`) | OK |
| 5 | Identifier ≤ 320; login password ≥ 1; new ≥ 12; reauth 1-128 (E1 fixed); invitation token 40-256 | C x5 | | OK x5 |
| 9, 10 | Who uses: External client; User | V x2 | | NONE x2 |
| 16, 24, 25 | Rows AUT-09, AUT-08 (no web caller), AUT-10 (User) | C x3 | | OK x3 |
| 17-23 | Rows AUT-03, 01, 02, 04, 05, 06, 07 with "External client" | W x7 | E2 | OK x7 |
| 31 | Screen Change password dialog | C | | OK |
| 35-36 | Data Login Session, Owner | C x2 | | OK x2 |
| 37 | Data "identity" | V | | NONE |
| **Totals** | **32** | **C 19, W 9, U 0, V 4** | | **OK 22, NEAR 4, WRONG 1, NONE 5** |

### C2.2 R: Account authentication and session management (`fn-rules--cap-fc749882.md`, 34 rules, no flags)

| Rule | Class | Evidence / note |
|---|---|---|
| BR-AUT-01, 02, 04, 06, 07, 10, 11, 12, 13, 15, 18, 20, 21, 22, 23, 24, 25, 26, 27, 29, 30, 31, 32, 33 | C x24 | cited lines verified; 06/07 E1 fixed; 32 E11 fixed |
| BR-AUT-03, 08 | V x2 | duplicates |
| BR-AUT-05 "Next must be at least 12" | V | variable name; the false flag of round three is gone |
| BR-AUT-09 "Purpose must match the required format" | V | `login\|link\|invitation` not given |
| BR-AUT-14 "Authentication required when no auth session is present" | V | dead code after `require_account_write` (`core/auth/routes.py:735-737`) |
| BR-AUT-16, 17 | V x2 | internal retry, invariant |
| BR-AUT-28 "_PASSWORD_INCORRECT" | V | raw constant; user sees "Password is incorrect" |
| BR-AUT-34 "Logging in applies a calculation with no further details" | V | the formula is on the cited line (`:226`) |
| BR-AUT-19 "remaining count > 0" | W | TTL seconds (`:195-205`) |
| **Totals** | **34: C 24, W 1, U 0, V 9**. Cite: **OK 34** |

### C2.3 UC-AUT-05 Authenticate owner sign-in with password (`fn-uc--UC-AUT-05.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal | C | | NEAR |
| 9 | Actors "External client" | W | E2 (`apps/web/src/app/(public)/login/page.tsx`) | WRONG |
| 10 | Trigger POST /login | C | | OK |
| — | (no precondition: E9 fixed; Origin still absent) | | | |
| 15 | Step 1 | C | | NEAR |
| 16 | Identifier ≤ 320, password ≥ 1 | C | | OK |
| 17 | Format check (duplicate) | V | | OK |
| 18, 19 | CSRF cookie and token valid; expiry window | C x2 | `core/auth/dependencies.py:63-74` | OK x2 |
| 20 | "address or globally" | W | N6 | OK |
| 21, 22 | Reads owner; creates session | C x2 | | OK x2 |
| 23 | Backoff delay as a main-flow step | W | failure path only (`core/auth/routes.py:218-227, 327`) | OK |
| 27, 29, 31, 32 | CSRF not configured; lock 429; incorrect x2 | C x4 | | OK x4 |
| 28 | "…or the global attempt limit is exceeded" | W | new #11 | OK |
| 30 | "Invalid email identifier" | W | 401 "Email or password is incorrect" (`:360-364`) | OK |
| 33 | "Password must contain 12 to 128 characters" | W | N2 | WRONG |
| 37 | Post | C | | OK |
| 41-57 | BR-AUT-01, 07, 13, 27, BR-GEN-36, 50, 57, 62, 64, 70, 83, 85 | C x12 | | OK x12 |
| 44, 50 | BR-AUT-19; BR-GEN-55 | W x2 | | OK x2 |
| 46, 47, 55 | BR-AUT-34; BR-GEN-01; BR-GEN-82 | V x3 | | OK x3 |
| **Totals** | **37: C 25, W 8, U 0, V 4** | | | **OK 33, NEAR 2, WRONG 2** |

### C2.4 UC-AUT-10 Change account password (`fn-uc--UC-AUT-10.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal | C | omits the current-password check | NEAR |
| 9 | Actors | V | | NEAR |
| 10, 19 | Trigger and step 1 | C x2 | `web/account/change-password-dialog.tsx:147-149` | NEAR x2 |
| 15 | Requires account write | C | `core/auth/routes.py:655` | OK |
| 20 | "checks the incoming request" | V | | OK |
| 21-25 | Attempts; reads account; CSRF; must differ; sessions ended and new one issued | C x5 | | OK x5 |
| 29, 30, 32-34 | 429; 401; CSRF; not configured; same password | C x5 | | OK x5 |
| 31 | "Invalid email identifier" | W | no email here (`core/auth/public.py:83-88`) | OK |
| 38 | Post | C | | OK |
| 42, 44, 46-49, 51-54 | BR-AUT-04, 33, BR-GEN-36, 42, 45, 50, 57, 62, 64, 70 | C x10 | | OK x10 |
| 43, 45 | BR-AUT-05; BR-GEN-01 | V x2 | | OK x2 |
| 50 | BR-GEN-55 | W | | OK |
| 58 | Screen | C | | OK |
| **Totals** | **32: C 26, W 2, U 0, V 4** | | | **OK 28, NEAR 4** |

## L. Detail: lifecycle group

| Page | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| Task | Purpose | V | | OK |
| Task | 6 states incl. "inbox (initial)" | C x6 | `modules/tasks/schemas.py:9, 20`, `modules/tasks/models.py:91` | OK x6 |
| Task | "status can be set to any of the states above in: Mark task state, Update…" | W | new #1 | OK |
| Task | "Restrictions are listed under Rules That Depend on the State" | V | | OK |
| Task | BR-TAS-51 | W | new #2 | OK |
| Goal | Purpose | V | | OK |
| Goal | 4 states incl. "active (initial)" | C x4 | `modules/goals/schemas.py:12, 39`, `modules/goals/models.py:43` | OK x4 |
| Goal | BR-GOA-22; BR-TAS-52 | C x2 | | NEAR, OK |
| Goal | BR-GOA-24 | W | | OK |
| Owner | Purpose | V | | OK |
| Owner | active (initial), disabled | C x2 | `core/auth/models.py:30, 54-56` | OK x2 |
| Owner | "Once disabled, the owner account can move to active" | C | account 1 only (`core/auth/recovery.py:30-81`) | OK |
| Owner | "The records do not describe what triggers the return to active" | W | new #9 | OK |
| Owner | BR-ACC-16, BR-ACC-19, BR-AUT-27, BR-GEN-64, BR-GEN-65 | C x5 | | OK x5 |
| Owner | Diagram `[*] --> active`; `disabled --> active` | C x2 | | NONE x2 |
| Owner | Diagram `ANY --> disabled` | V | only active accounts can request deletion | NONE |
| Deletion phase | Purpose | V | | OK |
| Deletion phase | States: only "complete" | W | new #7 | OK |
| Deletion phase | "changes to complete from any of its prior states" | W | only after `verify` | OK |
| Deletion phase | "no starting state is excluded" | V | duplicate | OK |
| Deletion phase | "The record does not name the individual prior states" | W | `core/auth/deletion_cleanup.py:201-238` | OK |
| Deletion phase | "Once completed, final state" | C | `core/auth/deletion_worker.py:53-57, 85` | OK |
| Deletion phase | BR-ACC-35 | V | internal guard | OK |
| Deletion phase | Diagram `[*] --> queued` | C | `core/auth/deletion_routes.py:122` | NONE |
| Deletion phase | Diagram `ANY --> complete` | W | | NONE |
| Deletion status | Purpose | V | | OK |
| Deletion status | failed, queued (initial), running, succeeded | C x4 | `core/auth/deletion_models.py:20, 35` | OK x4 |
| Deletion status | "any state → running" | W | new #8 | OK |
| Deletion status | queued → failed; running → failed | C x2 | `core/auth/deletion_worker.py:130-136` | OK x2 |
| Deletion status | BR-ACC-35 | V | | OK |
| Deletion status | Diagram `[*] --> queued`, `queued --> failed`, `running --> failed` | C x3 | | NONE x3 |
| Deletion status | Diagram `ANY --> running`, `ANY --> succeeded` | W x2 | new #8 | NONE x2 |
| **Totals** | **54: C 33, W 11, U 0, V 10** | | | **OK 43, NEAR 1, NONE 10** |

## M. Detail: catch-all sample (`fn-rules--cap-gen.md`, 40 of 88)

| Rules | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-GEN-01, 07, 12, 16, 18, 25, 27, 29, 34, 36, 38, 42, 45, 47, 49, 51, 53, 58, 60, 62, 64, 67, 69, 71, 78, 84 | C x26 | verified, e.g. 07 `core/auth/deletion_schemas.py:20`; 34 `core/auth/public.py:371-372`; 58 `core/auth/dependencies.py:104-105`; 60 `core/auth/schemas.py:24-29`; 67 `modules/goals/public.py:173-174`; 71 `modules/tasks/public.py:253-256`; 84 `modules/goals/models.py:60`, `modules/tasks/models.py:54` | OK x26 |
| BR-GEN-03, 05, 14, 23, 82, 86 "must pass its custom check / required format / has a value limit" | V x6 | values not given | OK x6 |
| BR-GEN-09 "DueInstantOffsetRequired" | V | raw message key | NEAR |
| BR-GEN-20 "Password must contain 12 to 128 characters" | V | unscoped; true only for recovery and invitation enrollment | OK |
| BR-GEN-31 "A session digest is required" | V | | OK |
| BR-GEN-40 "Reauthentication required when the **request** age is missing…" | V | age of the last reauthentication (`core/auth/routes.py:425-430`) | OK |
| BR-GEN-56, 75 | V x2 | internal guards | OK x2 |
| BR-GEN-73 "Rejected with 'Workspace owner required'" | V | no condition | OK |
| BR-GEN-80 "Calculated values are recomputed from the current data each time they are needed" | U | cited line is a seed loop (`modules/tasks/seed.py:122`) | WRONG |
| **Totals** | **40: C 26, W 0, U 1, V 13** | | **OK 38, NEAR 1, WRONG 1** |

The catch-all is accurate but low-value: 26 correct rules are mostly export fences, seed guards and auth internals that no BA or tester would test. It shrank from 134 to 88 rules; the task create/update rules left it, the auth and deletion rules did not.
