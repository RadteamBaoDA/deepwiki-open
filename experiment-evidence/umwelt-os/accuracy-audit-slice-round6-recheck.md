# Accuracy audit, round six recheck (slice15 vs slice13; developer slice3 vs slice2)

Source of truth: `RadteamBaoDA/Umwelt-OS` at `31d120c` (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`).
Pages: functional `slice15-functional_pages/` (new) against `slice13` (round six). Developer `slice3-design_pages/` (new) against `slice2-design_pages/` (developer audit v2).
Audit date: 2026-12-10. Read only. No `.env` read. No page or repo changed. This file is the only output.

## Scope and method

- Classes C / W / U / V and the counting rules are those of round six (Scope section of `accuracy-audit-slice-round6.md`).
- Unchanged statements keep their round-six class. Only changed, new and removed statements were re-read against the source.
- An exception row (When + Result) is one statement. A filled "Shown to the user" cell is a second one.
- A sequence `break` block is counted as one statement (one arm). Round six did the same.
- The tests page now has a header: "—" in Coverage means "no test was linked", not "no test exists". So every "—" coverage cell is now V, not W. This is why items 62-72 are NOW-VAGUE.
- Step 1 classes: FIXED-CORRECT, REMOVED (gone, and rightly), REMOVED-BUT-REAL (gone, but a user can trigger it: a loss), STILL-WRONG, CHANGED-STILL-WRONG, NOW-VAGUE.
- ID stability: UC ids and page keys are stable. Exception numbers (E#) shifted where rows were dropped or merged. Test ids were renumbered (68 rows became 57), so test items were matched by scenario text. Several titles changed (e.g. "Mark a task's state", "Accept plan proposal", "Sign in user with login credentials", "Account and Session Management", "Goal and task management").

## Part 1, step 1: every round-six W item

| # | Page | Round-six statement (short) | slice15 | Note / evidence |
|---|---|---|---|---|
| 1 | Delete task | Note "status set from request" | STILL-WRONG | Same Note. Delete takes no status (`modules/tasks/public.py:776-853`). |
| 2 | Delete task | break "at most two distinct goals" | REMOVED | Correct: one goal (`tasks/public.py:377, 795-802`). |
| 3 | Delete task | E2 same | REMOVED | Correct. |
| 4 | Delete task | E7 reconcile ≤2 goals | REMOVED | Correct (`goals/public.py:497-498`). |
| 5 | Create task | Side effects (conditional): Goal | STILL-WRONG | A new task is never a milestone. |
| 6 | Create task | break ≤2 goals | REMOVED | Correct. |
| 7 | Create task | Step 10 "may update the Goal" | CHANGED-STILL-WRONG | Now "may update the linked goal to record the new task and its progress". Worse: the goal never records a new task (`goals/public.py:519-537`). |
| 8 | Create task | E2 ≤2 goals | REMOVED | Correct. |
| 9 | Create task | E6 reconcile ≤2 | REMOVED | Correct. |
| 10 | Create task | Postcondition "may update the Goal" | CHANGED-STILL-WRONG | Same rewording as 7. |
| 11 | Create task | BR-TAS-10 idempotency scope | REMOVED | Correct: `create_task` passes no key (`tasks/public.py:462-464`). |
| 12 | Mark task | break ≤2 goals | REMOVED | Correct: `sorted({…})` of two ids (`tasks/public.py:377`). |
| 13 | Mark task | E3 same | REMOVED | Correct. |
| 14 | Mark task | E14 reconcile ≤2 | REMOVED | Correct. |
| 15 | Update task | break ≤2 goals | REMOVED | Correct. |
| 16 | Update task | E3 same | REMOVED | Correct. |
| 17 | Update task | E14 reconcile ≤2 | REMOVED | Correct. |
| 18 | Update goal | E7 "or repeat a task link" | CHANGED-STILL-WRONG | Now E6, reworded. IDs are de-duplicated first (`goals/public.py:612-614`). |
| 19 | Update goal | E10 lookup ≤100 unique | CHANGED-STILL-WRONG | Now E9. Cannot fire (`tasks/public.py:916-917`). |
| 20 | Update goal | BR-GOA-18 "or repeat" | STILL-WRONG | Same as 18. |
| 21 | Accept plan | E14 task due XOR message | STILL-WRONG | User gets "proposal due_date and due_at are mutually exclusive" (`goals/schemas.py:194-195`). |
| 22 | Accept plan | E17 Shown "Goal revision conflict…" | REMOVED | Correct: the row is gone. A TaskConflict here is a 500 (`goals/routes.py:36-58`). |
| 23 | Accept plan | BR-TAS-39 listed | STILL-WRONG | Same as 21. |
| 24 | Change password | break "Invalid email identifier" | REMOVED | Correct: no email on this path (`core/auth/routes.py:650-695`). |
| 25 | Change password | E6 same | REMOVED | Correct. |
| 26 | Change password | E7 same | REMOVED | Correct. |
| 27 | Change password | BR-GEN-63 listed | REMOVED | Correct. |
| 28 | Change password | BR-GEN-77 listed | REMOVED | Correct. |
| 29 | Login | Step 9 "calculates a delay before responding" | CHANGED-STILL-WRONG | Now "calculates the delay applied to login attempts", still a main-flow step. Backoff is set only after a failure (`routes.py:218-227`). |
| 30 | Login | E6 55P03 "Authentication state changed" | STILL-WRONG | User gets 503 "Sign-in is temporarily busy; retry shortly" (`routes.py:375-385`). |
| 31 | Login | E7 invalid email | FIXED-CORRECT | Merged into E7 "401: Email or password is incorrect" (`routes.py:352-364`). |
| 32 | Login | E8 invalid email | FIXED-CORRECT | Merged into the same row. |
| 33 | Login | E11 password 12-128 | STILL-WRONG | Login is 1-128 (`core/auth/schemas.py:62`). |
| 34 | Login | BR-GEN-57 listed | STILL-WRONG | Same as 30. |
| 35 | F: tasks | Prose "filter … at most 100 unique IDs" | REMOVED | Correct: the prose was shortened and the sentence is gone. |
| 36 | F: tasks | UC-TAS-06 break "instant filters…" | FIXED-CORRECT | Now "Invalid task filters" (`tasks/routes.py:99-107`). |
| 37 | F: tasks | UC-TAS-06 step 1 raw list | STILL-WRONG | Same raw text. |
| 38 | F: tasks | UC-TAS-06 E1 filter message | FIXED-CORRECT | Now 422 "Invalid task filters". |
| 39 | F: tasks | BR-TAS-48 listed | STILL-WRONG | Still the inner message. |
| 40 | F: tasks | Mock "Mark {title}" button | REMOVED | Correct: no such button. |
| 41 | F: goals | UC-GOA-05 break lookup | STILL-WRONG | Cannot fire. |
| 42 | F: goals | UC-GOA-05 E2 lookup | CHANGED-STILL-WRONG | Reworded, still listed. |
| 43 | F: goals | UC-GOA-04 break lookup | STILL-WRONG | Cannot fire. |
| 44 | F: goals | UC-GOA-04 E1 lookup | CHANGED-STILL-WRONG | Reworded, still listed. |
| 45 | F: goals | Task form Title rule BR-GOA-06 | FIXED-CORRECT | Now the task title rule (`tasks/schemas.py:18`). |
| 46 | F: goals | Mock "Mark" button | REMOVED | Correct. |
| 47 | F: goals | ER `Task }o--\|\| Goal` | FIXED-CORRECT | Now zero-or-one (`tasks/models.py:95`). |
| 48 | F: auth | Map "change password" R Owner | STILL-WRONG | Still R; it writes the hash (`routes.py:676-688`). |
| 49 | R: tasks | BR-TAS-48 message | STILL-WRONG | Same as 39. |
| 50 | R: goals | BR-GOA-18 "or repeat" | CHANGED-STILL-WRONG | Reworded, same claim. |
| 51-58 | Tests | 8 rows ≤2 goals / reconcile ≤2 | REMOVED | Correct: rows gone in the renumbered list. |
| 59 | Tests | 01-15 expects task due XOR message | STILL-WRONG | Same as 21. |
| 60 | Tests | 01-16 expects "goal_id must identify an active goal" | STILL-WRONG | Accept checks status first (`goals/public.py:1016-1019`). |
| 61 | Tests | 01-18 expects "Goal revision conflict" | CHANGED-STILL-WRONG | Now expects "Server-generated accepted task ID is already occupied". The real response is a 500; the user sees "Could not accept this proposal…" (`proposal-review.tsx:117`). |
| 62-72 | Tests | Coverage "—" where a test exists (11 cells) | NOW-VAGUE | Header now says "—" means not linked. |
| L1 | Lifecycle: Owner | "records do not state what triggers return to active" | NOW-VAGUE | Reworded to a hedge; recovery is still not named (`core/auth/recovery.py`). |
| L2 | Lifecycle: deletion phase | only "complete" | CHANGED-STILL-WRONG | New text: "each request it handles is marked complete in that run". A sweep does at most one stage per operation; `complete` only via finalize (`deletion_worker.py:54, 120-125`). |
| L3 | Lifecycle: deletion phase | "from any earlier state" | CHANGED-STILL-WRONG | New text: "does not need to pass through intermediate states". Phases go queued → … → verify → complete (`deletion_cleanup.py:201-238`). |
| L4 | Lifecycle: deletion phase | "no other state changes" | NOW-VAGUE | Hedged wording. |
| L5 | Lifecycle: deletion phase | diagram `ANY --> complete` | STILL-WRONG | Same edge. |
| L6 | Lifecycle: deletion status | `ANY --> running` | STILL-WRONG | `running` only from queued/failed (`deletion_worker.py:85-96`). |
| L7 | Lifecycle: deletion status | `ANY --> succeeded` | STILL-WRONG | Also new sentence "success is reachable from any state" (W). |

Counts (main 72): FIXED-CORRECT 6, REMOVED 30, REMOVED-BUT-REAL 0, STILL-WRONG 16, CHANGED-STILL-WRONG 9, NOW-VAGUE 11.
Counts (L1-L7): NOW-VAGUE 2, CHANGED-STILL-WRONG 2, STILL-WRONG 3.
All 79: FIXED 6, REMOVED 30, REMOVED-BUT-REAL 0, STILL 19, CHANGED-STILL 11, NOW-VAGUE 13.

## Part 1, step 2: regressions

### (a) Dropped guards

I diffed exception rows slice13 → slice15 by rule ID plus message (223 rows → 193). 24 rows are truly gone and 6 were merged.

All 24 dropped rows were checked against the source (sample asked: at least 15). All 24 are correct removals. None is REMOVED-BUT-REAL.

- 16 rows "Invalid email identifier" (BR-GEN-63, BR-GEN-77) on UC-ACC-01, UC-AUT-01, 02, 03, 04, 06, 07, 10. `get_active_account` catches the ValueError (`core/auth/public.py:85`) and the user gets 401 "Authentication required". Login catches it too (401 "Email or password is incorrect").
- 8 rows of the two-goal guard and the reconcile bound on UC-TAS-02, 03, 04, 05. Create and delete pass one goal; update passes a de-duplicated pair (`tasks/public.py:377`; `goals/public.py:432-433, 497-498`).
- 6 merges, all correct: "task missing" ×3 into "404 Task not found"; revision_exhausted into the stale row on UC-GOA-02 and UC-GOA-03; login E8 into E7.

Guards the generator should also have dropped, but did not:
- UC-ACC-03 (Google callback, outside the sample) still lists "Invalid email identifier" as E2, E3 and a break arm. The callback catches it and redirects (`routes.py:1072-1075`).
- Accept plan E4 and E15 (R3, R4 below), update-goal E9 (item 19), UC-GOA-04/05 lookups (items 42, 44).
- Login 55P03 was not remapped to 503 (item 30).

### (b) Exception rows whose Result changed to the route's status/message

Each changed Result was checked. The remaps are correct: 404 "Task not found" (×3), 401 "Email or password is incorrect" (login), 422 "Invalid task filters" (UC-TAS-06), 409 stale (goals). Two changed rows are W, but for reachability, not for the mapping (R3, R4).

### New W (4)

| R | Page | Statement | What the code says | Evidence |
|---|---|---|---|---|
| R1 | Update goal (UC-GOA-03) | E3 "Shown to the user" gives the goal *delete* conflict text | The edit form shows `goal.conflictDraftRetained` ("This goal changed elsewhere. Your draft is retained…") | `web/goals/goal-form.tsx:116, 371`; delete text is `goal-detail.tsx:490` |
| R2 | Update goal | The matching break arm with the delete text | Same as R1 | same |
| R3 | Accept plan (UC-TAS-01) | E4 "422 Accepted task manifest exceeds 100 entries" | `PlanProposal.tasks` max_length 100; cannot fire. Changed row; round six missed it. | `goals/schemas.py:174`; `tasks/public.py:869-870` |
| R4 | Accept plan | E15 "422 goal_id must identify an active goal" | Accept checks `goal.status != "active"` under lock first. Changed row; round six missed it. | `goals/public.py:1016-1019` |

### New V

- UC-GOA-01 and UC-GOA-03: the Goal sentence went back to a template. The goals feature map gained 2 template Goal cells.
- UC-TAS-05 step 5 "The system verifies task."
- UC-TAS-01 step 7 "recalculates completed at" (raw field name).
- UC-AUT-07 Goal cell shows the raw constant `_PASSWORD_INCORRECT`.
- F: auth prose renders as "- … - …" on one line.

### Losses (REMOVED-BUT-REAL facts, not step-1 items)

- The password-mismatch rule (BR-GEN-02) is no longer linked to the "Confirm new password" mock field. It is real (`web/account/change-password-dialog.tsx:72, 127-134`).
- The checkbox disabled condition (admin viewer or pending, `task-list.tsx:184`) went with the fake Mark button.
- Feature-page prose shrank. Correct limits are gone, e.g. description ≤10,000, new password ≥12, cursor ≤512. Net change in C: tasks -7, goals -9, auth -6.

## Part 1, step 3: updated totals (main sample, 18 pages)

Unchanged statements keep their round-six class. Only changed, new and removed statements were re-read.

| Page | All elements (n: C/W/U/V) | Old element types (n: C/W/U/V) |
|---|---|---|
| F: tasks | 81: 63/2/0/16 | 36: 21/2/0/13 |
| F: goals | 117: 86/4/0/27 | 40: 22/2/0/16 |
| F: auth | 68: 53/1/0/14 | 20: 15/0/0/5 |
| R: tasks | 60: 41/1/0/18 | same |
| R: goals | 25: 19/1/0/5 | same |
| R: auth | 36: 23/0/0/13 | same |
| Delete task | 51: 40/1/0/10 | 34: 27/0/0/7 |
| Create task | 48: 34/3/0/11 | 35: 24/3/0/8 |
| Mark task | 61: 47/0/0/14 | 48: 38/0/0/10 |
| Update task | 65: 53/0/0/12 | 48: 39/0/0/9 |
| Update goal | 50: 34/5/0/11 | 38: 26/3/0/9 |
| Create goal | 35: 27/0/0/8 | 25: 19/0/0/6 |
| Accept plan | 75: 52/4/0/19 | 59: 39/4/0/16 |
| Change password | 50: 41/0/0/9 | 37: 30/0/0/7 |
| Login | 55: 40/4/0/11 | 44: 32/4/0/8 |
| Lifecycle: Task | 13: 10/0/0/3 | same |
| Lifecycle: Goal | 7: 6/0/0/1 | same |
| Tests: tasks | 114: 44/3/0/67 | same |

| View | Round six (slice13) | Recheck (slice15) |
|---|---|---|
| All elements | 1090: C 71.5% / W 6.6% / U 0.4% / V 21.6% | 1011: C 713 (70.5%) / W 29 (2.9%) / U 0 / V 269 (26.6%) |
| All elements, without tests page | 954: 71.5 / 5.2 / 0.4 / 22.9 | 897: C 669 (74.6%) / W 26 (2.9%) / U 0 / V 202 (22.5%) |
| Old element types | 791: 69.8 / 7.2 / 0.4 / 22.6 | 719: C 475 (66.1%) / W 23 (3.2%) / U 0 / V 221 (30.7%) |
| Old types, without tests page | 655: 69.5 / 5.3 / 0.5 / 24.7 | 605: C 431 (71.2%) / W 20 (3.3%) / U 0 / V 154 (25.5%) |

W fell by more than half. C% is flat with the tests page and up without it. V% rose, mostly from the 67 V coverage cells and the shorter, more template-like prose. U went to 0 because the "AI-proposed" sentences were cut with the prose.

### Groups

| Group | Round six | Recheck |
|---|---|---|
| Exception rows (When + Result) | 106: 71/20/0/15 | 91: 69/9/0/13 |
| "Shown to the user" cells | 8: 7/1/0/0 | 15: 14/1/0/0 |
| Sequence arrows / break arms | 129: 89/9/1/30 | 128: 94/4/0/30 |
| Mock elements | 45: 41/2/0/2 | 43: 42/0/0/1 |
| Mock rules | 23: 7/1/0/15 | 13: 4/0/0/9 |
| ER relations | 2: 1/1 | 2: 2/0 |
| Feature-map edges | 1 W | unchanged, 1 W (item 48) |

Remaining exception-row W (9): Update goal E6 (18), E9 (19); Accept E4 (R3), E14 (21), E15 (R4); Login E6 (30), E10 (33); UC-GOA-05 E2 (42); UC-GOA-04 E1 (44).
Remaining arrow W (4): Delete Note (1), two lookup breaks (41, 43), R2.

## Remaining W in the main sample, by cause (29)

| Cause | Count | Items |
|---|---|---|
| Guard reachability judged per helper, not per path (lookup bound, repeat link, accept manifest, active goal) | 11 | 18, 19, 20, 41, 42, 43, 44, 50, 60, R3, R4 |
| Inner message instead of the one the user gets (schema runs first, route remaps, or 500) | 8 | 21, 23, 30, 34, 39, 49, 59, 61 |
| Effects the create path never runs (new task as milestone) | 3 | 5, 7, 10 |
| Old text not re-read (Note, step 9, password range, raw step) | 4 | 1, 29, 33, 37 |
| UI text taken from the wrong component action | 2 | R1, R2 |
| Map CRUD letter inferred from names | 1 | 48 |

Lifecycle (outside the 29): 5 old W remain (L2, L3, L5, L6, L7) and 3 new wrong sentences appeared ("each request it handles is marked complete in that run", "does not need to pass through intermediate states", "success is reachable from any state"). The lifecycle pages are still built from string matches, not from the transitions in code.

## Part 2: developer pages (slice3)

### The 10 wrong claims of the developer audit

| # | Claim (slice2) | In slice3? | Where / note |
|---|---|---|---|
| 1 | Invented web edges in the architecture diagram | No | Edges now c2→c3, goals→tasks, tasks→auth, tasks→goals. All real imports. |
| 2 | `GoalService` facade over an async session | Changed (moved) | Gone from architecture.md. Still on `component--modules-goals.md:88` (page not audited in full). |
| 3 | `create_task_in_uow` reconciles with goals | Yes | `component--modules-tasks.md:65`. Line 114 of the same page now says it right (reconcile is in `create_task`). |
| 4 | Checkbox for admin viewer; edit/delete gated for non-admins | Yes (reworded) | `architecture.md:217`. Checkbox is disabled for admins (`task-list.tsx:184`). The edit/delete sentence is now ambiguous (V). |
| 5 | CSRF endpoint / `_valid_csrf` updates `csrf_hash` | No (now correct) | `component--core-auth.md:146` cites `routes.py:1180` (GET /session). `key_flows.md:107` is also right. |
| 6 | Each request updates `last_seen_at` | Yes | `component--core-auth.md:146`, `key_flows.md:107`. |
| 7 | Edge `routes.py --> require_owner` | No | No dependency diagram. `require_owner` is described correctly (`core-auth.md:124`). |
| 8 | Invented identifiers (`auth_session_invalid`, `recover_sweep`, …) | No | None of the seven found by grep in slice3. A new invented set appears instead: `tasks.emit.task.created/updated/deleted` (`component--modules-tasks.md:88`). |
| 9 | `delete_task` checks the goal link | Changed | `component--modules-tasks.md:156` "fails … when the task is missing for a given goal". No longer an explicit goal-link check, but misleading (V). |
| 10 | Everything in JSONB; export snapshots stored | No (now correct) | `architecture.md:167` says "JSONB fields"; goals pages say digests are built and rechecked, not stored. |

Summary: 3 yes (#3, #4, #6), 2 changed (#2 moved, #9 now V), 5 no (#1, #5, #7, #8, #10).

### Full read of three pages

Unit = one sentence, table row or Mermaid edge (developer-audit method). Headings, code and Sources lines are not units. Counts are by hand, about ±5%.

| Page | slice2 (n: C/W/U/V) | slice3 (n: C/W/U/V) |
|---|---|---|
| architecture.md | 149: 137/8/0/4 | 153: 138/1/1/13 |
| component--core-auth.md | 137: 129/7/0/1 | 126: 123/1/0/2 |
| component--modules-tasks.md | 103: 96/4/2/1 | 119: 109/6/0/4 |
| Total | 389: 362 (93.1%) / 19 (4.9%) / 2 (0.5%) / 6 (1.5%) | 398: 370 (93.0%) / 8 (2.0%) / 1 (0.3%) / 19 (4.8%) |

Every W in slice3:

| Page:line | Statement | Source |
|---|---|---|
| architecture.md:217 | "The task completion checkbox is limited to the administrator viewer." | `apps/web/src/modules/tasks/task-list.tsx:184` `disabled={isAdminViewer \|\| …}` |
| component--core-auth.md:146 | "Each authenticated request refreshes `last_seen_at`" | `core/auth/dependencies.py:124-133`: only when `session_idle_hours` is set and more than `_LAST_SEEN_TOUCH_SECONDS` (300 s, line 22) passed |
| component--modules-tasks.md:21 | "It also publishes task change events." | `modules/tasks/descriptor.py:25` only declares them; create, update and delete pass `[]` to `commit_with_replay` (`modules/tasks/public.py:475-477, 656-658, 847-849`) |
| component--modules-tasks.md:37 | Bullet "Publish task change events." | same |
| component--modules-tasks.md:88 | "The module publishes three events … one for each task change" | same |
| component--modules-tasks.md:88 | "emitted through the producer bindings `tasks.emit.task.created` …" | No such identifiers anywhere in the repo (grep) |
| component--modules-tasks.md:65 | "`create_task_in_uow` creates tasks and reconciles goal links" | `modules/tasks/public.py:390-445` validates and adds only; reconcile is in `create_task` (465-474) |
| component--modules-tasks.md:172 | "Fence validation does not raise." | `modules/tasks/public.py:225` raises `ValueError("Task export validation input is invalid")` |

U (1): architecture.md:123 "AI-proposed plans".

V (19), main ones:
- architecture.md:25 meta ("This page describes…", "`apps/web` root has no description in the provided material").
- architecture.md:27 and :41 "`finalize_account_erasure` runs after workspace cleanup": finalize itself runs the workspace erasure (`deletion_worker.py:39`). Line 41 repeats line 27 (3 duplicate units); line 74 repeats line 31.
- architecture.md:35, :95 meta about page sections.
- architecture.md:81 table row "settings … `preferences-dialog.tsx`": the caller is in the account web module.
- architecture.md:217 "edit form and delete dialog are guarded for non-admin viewers": ambiguous.
- architecture.md:221 "exclude soft-deleted rows where `Task.deleted_at` is null": inverted wording.
- component--core-auth.md:94 meta ("declares no key symbols"); :154 "finally deletes the `Owner`" omits the account-1 tombstone case stated at :65.
- component--modules-tasks.md:25 path `apps/web/modules/tasks` (missing `src`); :106 "association relations" (only foreign keys, no `relationship()`); :148 "missing after it was loaded"; :156 "missing for a given goal" (item #9).

Reading: W on these three pages fell from 19 to 8. Most of the old W types (invented edges, invented identifiers, CSRF attribution) are gone. What is left: one reversed UI permission, one unconditional `last_seen_at`, one function-attribution error (#3), and a new cluster on events that are declared but never emitted, including invented binding names. V rose, mostly from meta text and duplicates.

## What could not be checked

- Runtime behaviour and the rendered UI. Messages the user sees were read from client code, not observed.
- Citations on slice15 pages were not re-checked line by line; only statements were.
- The round-six class of unflagged statements was assumed. Example: Accept E4 and E15 were counted as V/C in round six; they are now W (R3, R4) because the rows changed and were re-read.
- Lifecycle pages outside the main sample were not fully recounted; only L1-L7 and new sentences were read.
- Part 2 unit counts are by hand (about ±5%). Only three slice3 pages were read in full; `component--modules-goals.md` and `key_flows.md` were only grepped for the ten claims.
- The tasks-page mermaid/edge numbers in architecture.md (labels 13, 7) were not checked; only the edges were.
