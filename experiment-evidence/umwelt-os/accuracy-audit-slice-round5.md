# Accuracy audit, round 5: Umwelt-OS slice wiki (functional pages)

## Scope

- **Source checked:** `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c` (HEAD verified). Every `file:line` below is repository-relative at that commit. Web paths are shortened: `web/` = `apps/web/src/modules/`, `locales/` = `apps/web/locales/en-us/`.
- **Pages:** the `fn-*.md` files in `slice8-functional_pages/`. Round one: `accuracy-audit-slice.md` (`slice3`). Round two: `accuracy-audit-slice-round2.md` (`slice5`). Round three: `accuracy-audit-slice-round3.md` (`slice6`). Round four: `accuracy-audit-slice-round4.md` (`slice7`).
- **Method:** the same as round four, with three points made explicit for this round.
  - Every factual statement is counted, except headings, Confidence lines, Id lines, Traceability tables, "Test Scenarios" link lines and "see rules page" link lines.
  - Classes: **C** correct, **W** wrong, **U** unsupported, **V** vague. Citations: **OK**, **NEAR**, **WRONG**, **NONE**.
  - A negative claim is W when the code has the thing. Test rows count as two statements (scenario/expected, coverage).
  - Internal caller-contract guards a user can never trigger are V. A check listed under a use case whose server code path never runs it, or can never trigger it there, is W. A server check that does run on the endpoint stays C even when this screen never sends a payload that triggers it.
  - Duplicates are V. "(only when `idempotency_key is not None`)" checks are V, as in round four.
  - `api.ts` and other wrappers: NEAR on Goal/Actors lines; WRONG on UI elements, preconditions, rules and effects.
  - **New in round five (requested):** a sentence of the form "could not be worded in business terms" and a rule whose condition is raw code (`(condition: entities.get_entity_refs raises LookupError)`, `(only when \`body.purpose in {...}\`)`) is **V**. Round four classed some of these C. Effect: **14 statements move C → V** for method reasons alone (BR-GEN-49 on 6 pages, BR-TAS-49 x2, BR-AUT-11/26/29/31, BR-GEN-49/51 in the catch-all). Without this rule the main total would be 503 C (67.3%).
  - **New page element "Internal checks: BR-…":** the line itself is one statement. **C** when every rule it names cannot fire for a user on this use case; **W** when it names a rejection that a user (or the endpoint) can trigger with ordinary input; **V** when it only adds a theoretically reachable counter-exhaustion guard. A business-rule line that this page itself labels internal is classed **V** (internal guard, labelled), not W. Round four's strict reading would class 13 of those lines W (BR-GEN-56, BR-TAS-25/29/30 on Create; BR-GEN-56, BR-TAS-29/30 on Delete, Mark and Update). Under that reading the main total is **W 60 (8.0%)**, V 196.
  - "No calculation logic is specified for this rule." is V with a NEAR citation everywhere (round four was mixed OK/NEAR on similar empty lines).

### Sample, and how it maps to round four

| Round-four page | Round-five page (file) | Note |
|---|---|---|
| F: Owner task and goal management | same key `fn-feature--cap-81273fd8.md` | unchanged title |
| F: Owner goal and task management | **Goal and task management for owners**, same key `fn-feature--cap-3f0d8680.md` | renamed |
| F: Account authentication and session management | same (`fn-feature--cap-fc749882.md`) | |
| R: tasks / goals / auth | same files `fn-rules--cap-81273fd8.md`, `-3f0d8680.md`, `-fc749882.md` | 60 / 25 / 34 rules, as round four |
| UC-TAS-03 Delete task | same key | |
| UC-TAS-02 Create task | same key | |
| UC-TAS-04 Mark task state | same key | |
| UC-TAS-05 Update a task from the task form | UC-TAS-05 **Update task from task form** | |
| UC-GOA-03 Update goal | same | |
| UC-GOA-01 Create goal | UC-GOA-01 **Create owner goal** | no Screens section any more |
| UC-TAS-01 Accept proposed plan as tasks | UC-TAS-01 **Accept plan proposal to create goal tasks** | |
| UC-AUT-10 Change account password | same key | |
| UC-AUT-05 Authenticate owner sign-in with password | UC-AUT-05 **Authenticate external client login with password** | same subject; title now carries "external client" |
| Lifecycle: Task, Lifecycle: Goal | same files | |
| Test scenarios: tasks | same file (`fn-tests--cap-81273fd8.md`) | 70 to 52 rows (unreachable-guard rows removed) |

Extra groups, reported separately:
- **Lifecycle group:** all five `fn-lifecycle--*.md` pages (Task and Goal are in both).
- **Catch-all sample:** 88 rules again in `fn-rules--cap-gen.md`; the same 40 rows by `floor(k*88/40)+1`, which give the same IDs as round four: BR-GEN-01, 03, 05, 07, 09, 12, 14, 16, 18, 20, 23, 25, 27, 29, 31, 34, 36, 38, 40, 42, 45, 47, 49, 51, 53, 56, 58, 60, 62, 64, 67, 69, 71, 73, 75, 78, 80, 82, 84, 86.

Also read but not counted: `fn-uc--UC-GOA-02.md`, `fn-uc--UC-AUT-07.md`, `fn-overview.md`, `fn-rules--cap-b5c9ffed.md`, `fn-rules--cap-9056fbe1.md` (for "Rejected … when" direction).

## C. Totals

### Per page (main sample)

| Page | R4 Stmts | R4 C / W / U / V | R5 Stmts | R5 C / W / U / V | R5 Cite OK / NEAR / WRONG / NONE |
|---|---|---|---|---|---|
| F: tasks | 45 | 25 / 5 / 1 / 14 | 41 | 26 / 3 / 1 / 11 | 28 / 7 / 4 / 2 |
| F: goals | 48 | 27 / 4 / 1 / 16 | 51 | 31 / 0 / 1 / 19 | 26 / 10 / 9 / 6 |
| F: auth | 32 | 19 / 9 / 0 / 4 | 34 | 20 / 8 / 0 / 6 | 26 / 2 / 3 / 3 |
| R: tasks | 60 | 32 / 7 / 0 / 21 | 60 | 34 / 1 / 0 / 25 | 52 / 8 / 0 / 0 |
| R: goals | 25 | 18 / 3 / 0 / 4 | 25 | 18 / 1 / 0 / 6 | 22 / 3 / 0 / 0 |
| R: auth | 34 | 24 / 1 / 0 / 9 | 34 | 21 / 0 / 0 / 13 | 33 / 1 / 0 / 0 |
| Delete task | 42 | 24 / 11 / 0 / 7 | 38 | 25 / 0 / 0 / 13 | 27 / 7 / 4 / 0 |
| Create task | 48 | 22 / 14 / 0 / 12 | 44 | 21 / 7 / 0 / 16 | 33 / 7 / 4 / 0 |
| Mark task state (list) | 56 | 36 / 10 / 0 / 10 | 52 | 36 / 1 / 0 / 15 | 41 / 8 / 3 / 0 |
| Update task (form) | 56 | 37 / 11 / 0 / 8 | 52 | 38 / 1 / 0 / 13 | 40 / 8 / 4 / 0 |
| Update goal | 40 | 26 / 4 / 0 / 10 | 39 | 25 / 3 / 0 / 11 | 26 / 10 / 3 / 0 |
| Create goal | 25 | 21 / 1 / 0 / 3 | 25 | 19 / 1 / 0 / 5 | 20 / 4 / 1 / 0 |
| Accept plan | 60 | 39 / 3 / 1 / 17 | 61 | 38 / 3 / 0 / 20 | 48 / 8 / 5 / 0 |
| Change password | 32 | 26 / 2 / 0 / 4 | 31 | 21 / 1 / 0 / 9 | 26 / 5 / 0 / 0 |
| Login | 37 | 25 / 8 / 0 / 4 | 37 | 27 / 4 / 0 / 6 | 31 / 4 / 2 / 0 |
| Lifecycle: Task | 10 | 6 / 2 / 0 / 2 | 12 | 9 / 0 / 0 / 3 | 7 / 1 / 0 / 4 |
| Lifecycle: Goal | 8 | 6 / 1 / 0 / 1 | 7 | 6 / 0 / 0 / 1 | 4 / 1 / 0 / 2 |
| Tests: tasks | 140 | 96 / 27 / 0 / 17 | 104 | 74 / 13 / 0 / 17 | 0 / 52 / 0 / 52 |
| **Total** | **798** | **509 / 123 / 3 / 163** | **747** | **489 / 47 / 2 / 209** | **490 / 146 / 42 / 69** |

### Overall, five rounds

| | Pages | Stmts | Correct | Wrong | Unsupported | Vague | Cite OK | NEAR | WRONG | NONE |
|---|---|---|---|---|---|---|---|---|---|---|
| Round 1 | 16 | 299 | 167 (55.9%) | 62 (20.7%) | 2 (0.7%) | 68 (22.7%) | 168 (56.2%) | 45 (15.1%) | 63 (21.1%) | 23 (7.7%) |
| Round 2 | 17 | 633 | 390 (61.6%) | 87 (13.7%) | 0 | 156 (24.6%) | 432 (68.2%) | 85 (13.4%) | 54 (8.5%) | 62 (9.8%) |
| Round 3 | 18 | 592 | 387 (65.4%) | 83 (14.0%) | 1 (0.2%) | 121 (20.4%) | 396 (66.9%) | 81 (13.7%) | 60 (10.1%) | 55 (9.3%) |
| Round 4 | 18 | 798 | 509 (63.8%) | 123 (15.4%) | 3 (0.4%) | 163 (20.4%) | 544 (68.2%) | 130 (16.3%) | 40 (5.0%) | 84 (10.5%) |
| **Round 5** | 18 | **747** | **489 (65.5%)** | **47 (6.3%)** | **2 (0.3%)** | **209 (28.0%)** | **490 (65.6%)** | **146 (19.5%)** | **42 (5.6%)** | **69 (9.2%)** |
| Round 5, round-four strict reading of labelled internal rules | 18 | 747 | 489 (65.5%) | 60 (8.0%) | 2 | 196 (26.2%) | | | | |
| Round 4 without test page | 17 | 658 | 413 (62.8%) | 96 (14.6%) | 3 (0.5%) | 146 (22.2%) | 544 (82.7%) | 60 (9.1%) | 40 (6.1%) | 14 (2.1%) |
| Round 5 without test page | 17 | 643 | 415 (64.5%) | 34 (5.3%) | 2 (0.3%) | 192 (29.9%) | 490 (76.2%) | 94 (14.6%) | 42 (6.5%) | 17 (2.6%) |

### Separate groups

| Group | Round | Stmts | C / W / U / V | % C / % W | Cite OK / NEAR / WRONG / NONE |
|---|---|---|---|---|---|
| Lifecycle pages (all 5) | R4 | 54 | 33 / 11 / 0 / 10 | 61.1% / 20.4% | 43 / 1 / 0 / 10 |
| Lifecycle pages (all 5) | **R5** | **52** | **33 / 6 / 0 / 13** | **63.5% / 11.5%** | **32 / 2 / 0 / 18** |
| — Task | R5 | 12 | 9 / 0 / 0 / 3 | | 7 / 1 / 0 / 4 |
| — Goal | R5 | 7 | 6 / 0 / 0 / 1 | | 4 / 1 / 0 / 2 |
| — Owner | R5 | 12 | 8 / 0 / 0 / 4 | | 9 / 0 / 0 / 3 |
| — AccountDeletionOperation (phase) | R5 | 7 | 1 / 4 / 0 / 2 | | 5 / 0 / 0 / 2 |
| — AccountDeletionOperation (status) | R5 | 14 | 9 / 2 / 0 / 3 | | 7 / 0 / 0 / 7 |
| Catch-all sample (40 of 88) | R4 | 40 | 26 / 0 / 1 / 13 | 65.0% / 0% | 38 / 1 / 1 / 0 |
| Catch-all sample (40 of 88) | **R5** | **40** | **24 / 0 / 0 / 16** | **60.0% / 0%** | **38 / 2 / 0 / 0** |

**Reading the numbers:**
- **Wrong share cut by more than half** (15.4% to 6.3%; 123 to 47 W). Even under round four's stricter reading it is 8.0%. This is the largest single-round improvement so far.
- **The fix is mostly removal, not correction.** The unreachable lock/reconcile guards left the exception lists and the test page (test rows 70 to 52); the invented "complete/completed" states, inverted BR-TAS-26 and BR-GOA-19, the false BR-TAS-60, the false "512 references / 100 filter IDs" and the false "Task lifecycle: Mark sets any state" are gone. In most places the false text was replaced by **nothing**: "No calculation logic is specified for this rule." (17 occurrences in the sample), "The condition of this rule could not be worded in business terms." (BR-TAS-34, BR-GEN-36), "Internal checks: …". That is why **vague rose from 20.4% to 28.0%**. Correct share is up only 1.7 points.
- **The new "Internal checks" line is the main new W source.** It is right on 6 of 12 sampled use cases, but on 5 it hides a rejection the user can trigger (unknown goal ID on create/update task, goal deleted elsewhere on update goal/accept plan, expired session on change password), and those exceptions were in round four's lists.
- **Citations: WRONG slightly up (5.0% to 5.6%), NEAR up** because empty "no calculation" rules cite a line they do not describe, and lifecycle pages dropped per-state citations (NONE 10 to 18 in that group).
- **Auth barely moved.** Login fixed its E2 (global cap) and BR-AUT-19, but the "12 to 128" exception, the "external client" actor and the missing current-password check on change password remain; change password lost content (Goal line, sessions step, 401 exception).
- **Lifecycle group improved** (W 20.4% to 11.5%): Task and Goal pages are now error-free. All remaining lifecycle W are on the two account-deletion pages, unchanged.

## D. Status of round-four items

### The 15 round-two errors (N1–N15)

| # | Item | Status | Evidence (round-five page; code) |
|---|---|---|---|
| N1 | Create task lists accept-plan-only and unreachable checks | **PARTLY** | The four unreachable exceptions (> 2 goals, reconcile 2, 100 IDs, goal revision exhausted) and test rows 02-03/07/08/09 are gone (`fn-uc--UC-TAS-02.md:31-38`, tests 02-01…06). But the idempotency checks moved **into the main flow without a qualifier** (steps 5-6, `fn-uc--UC-TAS-02.md:24-25`; round four had "(when a key is supplied)"), and BR-TAS-10 stays unqualified (`:54`). Code: `create_task` never passes a key (`modules/tasks/public.py:462-464`; check at `:410`). |
| N2 | Login "password 12 to 128" | **STILL THERE** | `fn-uc--UC-AUT-05.md:32`, test TS-UC-AUT-05-07 (`fn-tests--cap-fc749882.md:86`), `fn-uc--UC-AUT-07.md:33`. Login password is 1-128 (`core/auth/schemas.py:62`); the 12-128 check is recovery/enrollment only (`core/auth/recovery.py:30-31`). |
| N3 | Milestone titles ≤ 100 | **FIXED** (stays) | BR-GOA-02/03 counts, BR-GOA-07 title ≤ 500. |
| N4 | Create "updates the goal"; update/delete silent | **PARTLY** (unchanged) | Update/delete conditional goal effect correct. Create still "Side effects (conditional): Goal", step 10, postcondition (`fn-uc--UC-TAS-02.md:11, 29, 43`); a new task is never a milestone, so the goal changes only if its stored progress was stale (`modules/goals/public.py:519-528`). |
| N5 | Linked task revision exhausted | **FIXED** (stays) | BR-GOA-10, UC-GOA-02. |
| N6 | Login attempts "across all addresses" | **PARTLY (better)** | E2 now correct: "more than 5 per address, or a non-login action more than 20 globally" (`fn-uc--UC-AUT-05.md:28`). Step 6 still "for the address and globally" (`:20`), contradicting E2 on the same page. `core/auth/routes.py:151-153, 168` |
| N7 | BR-AUT-26/48 as sign-in | **FIXED** (stays) | |
| N8 | Goal missing for active account | **FIXED** (stays) | BR-TAS-24. |
| N9 | "no acting user" inverted | **FIXED, but condition dropped** | BR-GEN-38 is now "Rejected with 'Authentication required'" with no condition (round four had the right one). `core/auth/public.py:347-348` |
| N10 | Milestone task "linked more than once" | **STILL THERE** | `fn-uc--UC-GOA-03.md:34`, BR-GOA-18. IDs are de-duplicated first (`modules/goals/public.py:612-614`). |
| N11 | "No goal specified" / locator wording | **FIXED** (BR-TAS-26), BR-TAS-34 now V | BR-TAS-26 direction is right (`fn-rules--cap-81273fd8.md`, `modules/tasks/public.py:795-802`); UC-TAS-03 E1 right. BR-TAS-34 became "could not be worded" (V, was W). UC-TAS-05 E2 "If no goal link is given and the task cannot be found" is true but odd ("given"). |
| N12 | Task rules as goal rules | **PARTLY** | BR-GOA-23/24 are now empty "No calculation logic" lines but still goal rules shown on every task page; BR-GOA-05 (accept-plan UI check) still on the goal rules page. |
| N13 | Task title as "Milestone title" | **FIXED** (stays) | |
| N14 | "marked as complete" / invented states | **FIXED** | No "complete/completed" states on any page (grep). BR-GOA-24, BR-TAS-54/59 are empty; BR-TAS-51 is now the correct `completed_at` rule. |
| N15 | Wrong user-visible messages | **PARTLY** | (a) fixed. (b) instant-filter message STILL (`fn-feature--cap-81273fd8.md:48`, BR-TAS-48; route returns "Invalid task filters", `modules/tasks/routes.py:99-107`). (c) proposal due XOR **worse**: UC-TAS-01 E13 now quotes the task message "due_date and due_at are mutually exclusive" (`fn-uc--UC-TAS-01.md:46`; user sees "proposal due_date and due_at are mutually exclusive", `modules/goals/schemas.py:194-195`); BR-TAS-39 and test 01-14 too. (d) STILL: "['Review current task', 'fetch tasks']" (`fn-feature--cap-81273fd8.md:40`). |

### Round-three gaps G1–G10

| # | Gap | Status | Evidence |
|---|---|---|---|
| G1 | Goal rules page content | **PARTLY** (unchanged) | Still absent: description/desired outcome ≤ 10000, "entity_ids must contain unique IDs", "manual_progress cannot be cleared", manual progress (`modules/goals/schemas.py:34-35, 57-58, 88-91`, `modules/goals/public.py:571-573, 710-714`). |
| G2 | Edit-task use case | **PARTLY** (unchanged) | UC-TAS-05 is still UC-TAS-04 with another trigger (diff: Goal, trigger, step wording, screen). No conflict UX. |
| G3 | Task field validation | **PARTLY** | Still absent: "status cannot be cleared" (`modules/tasks/schemas.py:74-75`), `completed_at` offset, default status (`inbox` API / `todo` form). |
| G4 | Conflict handling | **PARTLY** (unchanged) | 409 + `details.current_revision` (`modules/tasks/routes.py:48-55`) and UI recovery (`web/tasks/task-form.tsx:265-311`, `web/tasks/task-list.tsx:226-247, 357-369`, `web/tasks/task-detail.tsx:180`) absent. |
| G5 | Permissions | **STILL THERE** | "Requires workspace write" unexplained everywhere. |
| G6 | Task state rules and side effects | **PARTLY** | Delete: revision +1 and kept status/`completed_at` now stated (`fn-uc--UC-TAS-03.md:26-27`). Update: no revision +1 (`modules/tasks/public.py:639`), no done ↔ `completed_at` behaviour (BR-TAS-59 is empty; `:515-522`). Lifecycle: Task now says what Mark sends. |
| G7 | Goal lifecycle, manual progress, delete detaching, milestone toggle | **PARTLY, delete worse** | Goal lifecycle still has no change section although Update goal sets status freely (`modules/goals/public.py:701-703`, `web/goals/goal-form.tsx:198-199`). UC-GOA-02 no longer mentions detaching tasks at all ("passes the revision and linked-task checks"); `modules/tasks/public.py:968-994`. |
| G8 | Change password | **STILL THERE (worse)** | No current-password check (`core/auth/routes.py:670-671`) or "The current password is incorrect." (`locales/account.json:30`); the 401 exception is now hidden under "Internal checks" (see E-1c). |
| G9 | Login content | **STILL THERE** | Origin 403 (`core/auth/routes.py:311-312`), counters cleared on success (`:218-220`), omitted identifier = account 1 (`:352-358`), 503 busy (`:375-385`), session lifetime (`:411`) absent; backoff still main-flow step 9. |
| G10 | Auth fragmentation | **STILL THERE** | Google callback still UC-ACC-03 in Account deletion (`fn-feature--cap-b5c9ffed.md:18`). |

### Round-three new errors E1–E12

| # | Error | Status | Evidence |
|---|---|---|---|
| E1 | Current password 12-128 | **FIXED** (stays) | BR-AUT-06/08 1-128. |
| E2 | "External client" actor | **STILL THERE (spread)** | 7 rows in F: auth; plus new F: auth sentence "External clients sign in with an identifier and password" (`fn-feature--cap-fc749882.md:5`), UC-AUT-05 title and Goal "Let an external client sign in", overview "External clients can authenticate with a password". "Clients can confirm that their session is still valid" is now neutral (fixed). |
| E3 | "AI-proposed" plan | **PARTLY** | UC-TAS-01 Goal no longer says AI. Still in F: tasks ("AI-proposed plan"), F: goals ("plans proposed by AI"), `fn-overview.md:5`. `modules/goals/tools.py:3`, `locales/taskGoal.json:48` |
| E4 | Mark/Update copies | **STILL THERE** | diff shows only Goal, trigger, step wording, screen differ. |
| E5 | BR-GEN-123 / BR-GOA-24 states | **FIXED** (now empty) | BR-GOA-24 "No calculation logic is specified". |
| E6 | UC-GOA-01 step 4 "tasks that do not exist yet" | **WORSE (regressed)** | Back to "checks that the goal does not link tasks that do not exist yet" (`fn-uc--UC-GOA-01.md:22`). Code rejects **any** task link on create (`modules/goals/public.py:548-549`). E2 of the same page is right. |
| E7 | Create task hedges | **STILL THERE** | see N4. |
| E8 | Accept plan "Side effects (conditional): Task" | **STILL THERE** | Goal effects (milestones appended, progress, revision +1, manifest) absent (`modules/goals/public.py:1089-1102`). |
| E9 | "Requires get auth redis" | **FIXED** (stays) | Origin still not listed on login. |
| E10 | Goal title as "Milestone title" | **FIXED** (stays) | |
| E11 | BR-AUT-29 stored value | **FIXED** (stays) | BR-AUT-32 "when the binding proof is not stored" (`core/auth/routes.py:763-764`). |
| E12 | BR-GOA-03 flag | **FIXED** (stays) | |

### Round-four new errors (1–15)

| # | Error | Status | Evidence |
|---|---|---|---|
| 1 | Lifecycle: Task "any state in Mark task state" | **FIXED** | "The server accepts any of the states above … A screen may offer fewer values. Mark task state sends: done, todo." (`fn-lifecycle--Task.md:18`; `web/tasks/task-list.tsx:349`). The done ↔ `completed_at` invariant is still not on the page. |
| 2 | Invented states "complete, completed" | **FIXED** | grep finds none; BR-TAS-51 correct. |
| 3 | BR-TAS-26 inverted | **FIXED** | `modules/tasks/public.py:795-802` |
| 4 | BR-GOA-19 inverted | **FIXED** (direction) | Now "not all present". It still cannot fire (`modules/goals/public.py:622` passes `linked ∩ prior`), and UC-GOA-03 still lists it as an exception E7 (V). |
| 5 | Unreachable lock/reconcile guards on Delete/Mark/Update | **FIXED as exceptions, new error introduced** | Moved to "Internal checks" and out of the test page. Their BR lines are still listed. The same line now also hides BR-TAS-50, which is reachable on Create/Update (new E-1a). |
| 6 | BR-TAS-60 "deleted task excluded from calculations" | **FIXED** (now empty) | The real effect (the milestone stays and counts as incomplete, `modules/goals/public.py:519-525`) is still not stated. |
| 7 | Lifecycle phase: only "complete" | **STILL THERE** | `fn-lifecycle--AccountDeletionOperation-phase.md:9, 13`; phases at `core/auth/deletion_cleanup.py:201-238`. |
| 8 | Lifecycle status "any → running/succeeded" | **PARTLY** | Sentence now "moves to running from any prior state"; diagram still `ANY --> running`, `ANY --> succeeded` (`fn-lifecycle--AccountDeletionOperation-status.md:28-29`). `succeeded` is terminal and only reached from running (`core/auth/deletion_worker.py:53, 85-86`). |
| 9 | Lifecycle: Owner "trigger not described" | **FIXED (sentence removed), gap remains** | Page now says "A disabled Account Owner can move to active" without saying it is bootstrap recovery of account 1 only (`core/auth/recovery.py:30-81`, `core/auth/deletion_worker.py:42-49`). |
| 10 | UC-TAS-05 "title emptied" | **FIXED** | "If the title is cleared" (`fn-uc--UC-TAS-05.md:42`). |
| 11 | UC-AUT-05 E2 global limit | **FIXED** | `fn-uc--UC-AUT-05.md:28`; step 6 still wrong (N6). |
| 12 | F: tasks 512 / 100 IDs | **FIXED** | Both sentences removed; BR-TAS-01 now "Task cursor ≤ 512". |
| 13 | BR-TAS-08 "Goal expected revision" on Delete task | **STILL THERE** | `fn-uc--UC-TAS-03.md:50`; it is the task's own query parameter (`modules/tasks/routes.py:183`). |
| 14 | F: goals "the AI suggests" | **PARTLY** | That sentence is gone; "reviewing plans proposed by AI" remains (`fn-feature--cap-3f0d8680.md:5`). |
| 15 | Goal lines regressed to templates | **PARTLY** | Delete task and Mark now have real Goal sentences; Create goal too. Still templates: Create task, Update task, Update goal, Accept plan ("The system creates Task.", was a real, if AI-tainted, sentence); **new**: Change password "The system creates/deletes Sign-in Session." (round four C). |

### Round-four top-10 gaps

| # | Gap | Status | Evidence |
|---|---|---|---|
| 1 | Task status and completion | **PARTLY (better)** | Invented states gone; Mark sends done/todo stated; BR-TAS-51 right. Missing: done ↔ `completed_at` (BR-TAS-54/59 empty), default `inbox` vs form `todo`, "status cannot be cleared". `modules/tasks/models.py:48`, `modules/tasks/public.py:438, 515-522`, `modules/tasks/schemas.py:20, 74-75`, `web/tasks/task-form.tsx:248` |
| 2 | Unreachable guards as exceptions | **PARTLY (better)** | Moved to "Internal checks"; test rows gone. Still: Create steps 5-6 idempotency unqualified; BR lines still listed on each page; UC-GOA-03 E6/E7, UC-TAS-01 E3/E14/E15 still unreachable exceptions. |
| 3 | Conflict handling end to end | **STILL THERE** | see G4. |
| 4 | Permission meaning | **STILL THERE** | `core/workspaces/dependencies.py:158-168, 228-245`, `modules/tasks/routes.py:29-30`, `web/tasks/task-list.tsx:184` |
| 5 | Goal lifecycle and progress | **STILL THERE** | see G7; progress formula now not even given (BR-GOA-24 empty). |
| 6 | Change password | **STILL THERE (worse)** | see G8, E-1c. |
| 7 | Login | **PARTLY** | global cap fixed in E2 only; rest as G9. |
| 8 | Accept plan outcome | **STILL THERE** | Replay first (`modules/goals/public.py:1053-1064`), goal effects (`:1089-1102`), confirm dialog/receipt absent. |
| 9 | Account-deletion lifecycle pages | **STILL THERE** | phase list, terminal `succeeded`, 1-minute retry (`core/auth/deletion_worker.py:151`), 7-day receipt expiry (`:57, 174-183`). |
| 10 | Actors and UI vocabulary | **STILL THERE** | "User (not determined)" on all task/goal pages; "Mark {title} {state}"; raw code conditions (41 "(only when …)" across pages); 17 "could not be worded" lines across pages. |

## E. New errors since round four (most damaging first)

| # | Page and statement | What the code says | Evidence |
|---|---|---|---|
| 1a | **UC-TAS-02 Create task, UC-TAS-05 Update task, UC-TAS-04 Mark** "Internal checks: BR-GEN-56, BR-TAS-25, BR-TAS-29, BR-TAS-30, BR-TAS-50" (`fn-uc--UC-TAS-02.md:38`, `-05.md:44`, `-04.md:44`). Round four listed "Goal link is missing or foreign" as a reachable exception (C); it is now gone from the exceptions and labelled internal. | The task form's goal field is free text ("Enter a public goal ID. The owner API validates the reference."). An unknown or foreign goal ID is locked first and rejected with 422 "Goal link is missing or foreign" on create and on update (the form always sends `goal_id`). | `web/tasks/task-form.tsx:62, 209`, `locales/taskGoal.json:27`, `modules/tasks/public.py:459-461, 582-588`, `modules/goals/public.py:449-450`, `modules/tasks/routes.py:56-60` |
| 1b | **UC-GOA-03 Update goal** "Internal checks: BR-GEN-56, BR-GEN-72"; **UC-TAS-01 Accept plan** "Internal checks: BR-GEN-72"; also UC-GOA-02 (not sampled). BR-GEN-72 = "Rejected when the goal row cannot be found". Round four had "goal missing" as exceptions. | A goal deleted in another tab gives 404 `goal_not_found`; the UI shows "This goal no longer exists or is unavailable." | `modules/goals/public.py:400-401, 653-655, 806-808, 1048-1050`, `modules/goals/routes.py:42-45`, `locales/taskGoal.json:40` |
| 1c | **UC-AUT-10 Change password** "Internal checks: BR-GEN-36, BR-GEN-42, BR-GEN-50, BR-GEN-55, BR-GEN-57, BR-GEN-64". Round four listed the 401 as an exception (C). | BR-GEN-42 (session missing/expired) and BR-GEN-64 (account not active) give 401 "Authentication required" to a user whose session expired while the dialog was open. | `core/auth/routes.py:487-492, 523-534` |
| 2 | **UC-TAS-02 Create task** steps 5-6 "The system checks that the request does not break this rule: Invalid task materialization idempotency scope" / "checks whether the server-generated accepted task ID is already occupied", **without** the "(when a key is supplied)" qualifier round four had. | The create route never passes an idempotency key; both checks are skipped. | `modules/tasks/public.py:410-426, 462-464` |
| 3 | **UC-GOA-01** step 4 "checks that the goal does not link tasks that do not exist yet" (regression of round-three E6, fixed in round four). | Any task link on a new goal is rejected, existing tasks included. | `modules/goals/public.py:548-549` |
| 4 | **UC-TAS-01 E13** "rejects the request with the message 'due_date and due_at are mutually exclusive'" (round four paraphrased it correctly). | The proposal validator runs first and returns "proposal due_date and due_at are mutually exclusive"; the task-level check cannot be reached. | `modules/goals/schemas.py:194-195`, `modules/goals/public.py:963-975` |
| 5 | **Calculations emptied.** BR-TAS-54…60, BR-GOA-23, BR-GOA-24, BR-AUT-34, BR-GEN-80 all read "No calculation logic is specified for this rule." The formulas are one line each. Classed V, but a regression in content where rounds 1-4 had at least a statement. | Progress = completed milestones × 100 / all milestones, rounded to 1 decimal, kept when manual; `completed_at` = now when created done, kept/explicit/now when done, cleared otherwise; backoff 2^(n-3) s capped at 900 s after 3 failures. | `modules/goals/public.py:296-302, 525`, `modules/tasks/public.py:438, 515-522`, `core/auth/routes.py:225-227` |
| 6 | **Rule conditions lost.** BR-GEN-36 was "Rejected when the account ID is not 1 and multiple workspaces are not enabled" (C) and is now "could not be worded in business terms"; BR-GEN-38 lost "when there is no actor". | Both conditions are a single `if`. | `core/auth/public.py:69-70, 347-348` |
| 7 | **UC-AUT-10 Change password** Goal "The system creates/deletes Sign-in Session." and step 7/post "creates or deletes the Sign-in Session" (round four: "sessions ended and a new one issued", C). | All sessions of the owner are deleted, then one new session is issued for the caller. | `core/auth/routes.py:677-688` |
| 8 | **"External client" spreads** into UC-AUT-05's title and Goal ("Let an external client sign in"), a new F: auth sentence "External clients sign in with an identifier and password" and `fn-overview.md`. | The caller is the web login page. | `apps/web/src/app/(public)/login/page.tsx:278, 300` |
| 9 | **UC-GOA-02 Delete goal** (not sampled) no longer mentions detaching linked tasks (round four did). | Goal delete detaches every linked task, bumps each task revision, then hard-deletes the goal. | `modules/tasks/public.py:968-994`, `modules/goals/public.py:824-829` |
| 10 | **Lifecycle pages dropped per-state citations** (Task: todo, in_progress, blocked, done; Goal: completed, paused; deletion status: failed, running). Citation regression only (NONE 10 → 18 in the group). | States are in `modules/tasks/schemas.py:9`, `modules/goals/schemas.py:12`, `core/auth/deletion_models.py:20`. | |

Minor, outside the sample: BR-GEN-68 "Task export owner, kind or page limit is invalid" cites `goals/public.py:173-174` (the goal export check); the task one is `modules/tasks/public.py:154-155`.

Checked and found correct (new in round five):
- **Delete task page.** Goal sentence, all 9 steps, E1-E4, postconditions; BR-TAS-26 correct; no unreachable exception; BR-TAS-60 no longer false. 0 W on the page (was 11).
- **Lifecycle: Task change sentence** ("server accepts any … Mark task state sends: done, todo") is right (`modules/tasks/public.py:508`, `web/tasks/task-list.tsx:349`, `web/tasks/task-form.tsx:42-48, 81-88`).
- **Login E2 and BR-AUT-19** (lockout uses remaining TTL) are right (`core/auth/routes.py:168, 195-205`).
- **BR-TAS-32** is now worded and right (`modules/goals/public.py:930-938`); **BR-GEN-40, BR-GEN-73** now carry the right condition.
- **"Invalid email identifier"** is no longer a visible exception on login or change password (it is internal on both; right, because login catches it into 401, `core/auth/routes.py:360-364`).

## F. Structure checks requested

### Direction of every "Rejected … when …" statement

All "Rejected … when …" rules on the sampled pages, plus every such rule on `fn-rules--cap-gen.md`, `-b5c9ffed.md`, `-9056fbe1.md`, were checked for direction. **No inverted condition was found** (round four had two: BR-TAS-26, BR-GOA-19; both fixed). Remaining condition defects are of other kinds: BR-GOA-18 adds an impossible "or lists the same task more than once"; UC-AUT-05 step 6 says "and globally" for login; BR-GEN-38 has no condition; BR-TAS-34/BR-GEN-36 "could not be worded".

### "Internal checks: …" lines (new element)

| Page | Rules named | Verdict | Reason |
|---|---|---|---|
| UC-TAS-02 Create task | GEN-56, TAS-25, 29, 30, 50 | **W** | TAS-50 reachable (unknown goal ID, E-1a). Others cannot fire on create. |
| UC-TAS-03 Delete task | GEN-56, TAS-25, 29, 30, 50 | V | TAS-29/30/50, GEN-56 cannot fire; TAS-25 (goal revision exhausted) is reachable in principle when deleting a done milestone task flips the milestone (`modules/goals/public.py:519-534`). |
| UC-TAS-04 Mark task state | same | **W** | Endpoint-level: the same PATCH re-links goals (TAS-50). From the list screen it cannot fire. |
| UC-TAS-05 Update task | same | **W** | TAS-50 reachable from the form (E-1a). |
| UC-GOA-03 Update goal | GEN-56, GEN-72 | **W** | GEN-72 = 404 goal missing (E-1b). |
| UC-TAS-01 Accept plan | GEN-72 | **W** | 404 goal missing (E-1b). |
| UC-GOA-05, UC-GOA-04 (F: goals) | GEN-56 | C | Milestone task IDs are unique and ≤ 100 (`modules/goals/public.py:305-314`, `modules/goals/schemas.py:40`). |
| UC-AUT-05 Login | GEN-36, 55, 64 | C | All surface only as the listed generic 401. |
| UC-AUT-10 Change password | GEN-36, 42, 50, 55, 57, 64 | **W** | GEN-42/64 are a user-visible 401 (E-1c); GEN-50/57 are covered by the CSRF exception. |

Guards that cannot fire but are **still listed as exceptions**: UC-TAS-02 E4/E5 idempotency "(only when …)" and steps 5-6 (unqualified); UC-TAS-01 E3 "manifest exceeds 100" (invariant), E14 "goal_id must identify an active goal" (status checked first, `modules/goals/public.py:1016-1019`), E15 idempotency; UC-GOA-03 E6 "repeat a task link" (de-duplicated, `:612-614`), E7 "historical links" (intersection, `:622`).

### Lifecycle sentences "The server accepts any of the states above …" / "… sends: …"

Only `fn-lifecycle--Task.md` has them, and both are correct. The Goal page has no change section at all, though the goal form offers all four statuses and Update goal writes any (`web/goals/goal-form.tsx:198-199`, `modules/goals/public.py:701-703`); a "server accepts any; the goal form sends any of 4" sentence would be right there. The Owner page says "from any state to disabled" (only an active account can request deletion: V). The deletion-status sentence "moves to running from any prior state" is ambiguous; its diagram `ANY --> succeeded` is wrong.

### State names used in rule statements

All correct in the sample: `done` (BR-TAS-51), `active` (BR-TAS-52, BR-GEN-64), `disabled` (BR-ACC-16), `running` (BR-ACC-35). No invented names remain. The only wrong state list is the deletion-phase page (only "complete").

### "(only when …)" qualifiers

41 occurrences across pages (round four: 25). Still raw code (`\`body.purpose in {"login", "invitation"} and body.purpose == "invitation"\``), now counted V.

## G. Usefulness (separate from correctness)

Question: could a tester (a) understand what the use case does and (b) write acceptance tests from the page alone?

| Page | (a) | (b) | What is missing or misleading |
|---|---|---|---|
| UC-TAS-02 Create task | Yes | **Partly (slightly worse)** | Testable: title 1-500, description ≤ 10000, due XOR (API only; the form clears `due_date` when `due_at` is set, `web/tasks/task-form.tsx:207`), offset (the form blocks submit, `:287`), ≤ 100 unique entities, canonical entities, inactive goal. **Missing:** unknown goal ID → "Goal link is missing or foreign" (now hidden as internal); default status (API `inbox`, form `todo`); done → `completed_at` = now (BR-TAS-54 empty); 201/422; the UI message "Could not save the task changes." (`locales/taskGoal.json:24`). **Misleading:** steps 5-6 describe idempotency checks that never run; "may update the goal". |
| UC-TAS-05 Update task (form) | Yes | **Partly** | Testable: stale (409 with message), exhausted, due XOR, inactive goal, entities, `completed_at` only for done, link changed (race only). **Missing:** conflict UX ("This task changed elsewhere. Your draft is retained…", load current / use revision: `locales/taskGoal.json:16`, `web/tasks/task-form.tsx:265-311`); 404 → "This task no longer exists or is unavailable."; revision +1; moving between goals recalculates both; leaving done clears `completed_at`, staying done keeps it; unknown goal ID rejection (hidden); "status cannot be cleared". **Misleading:** the empty-patch error cannot happen from the form (it sends every field); "title cleared" is API-only (the form blocks blank titles); page identical to Mark task state. |
| UC-TAS-03 Delete task | Yes | **Mostly (better)** | Now accurate: soft delete, `deleted_at`, status/`completed_at` kept, revision +1, stale/exhausted, goal effect only for linked tasks. **Missing:** the confirm dialog "Delete task? This removes '{title}'. Linked goal progress will be refreshed…" (`locales/taskGoal.json:111-113`, `web/tasks/task-detail.tsx:236-259`); 409 text "Task revision is stale; no deletion was replayed." (`:17`, `task-detail.tsx:180`); 404 text; 204; that deleting a done milestone task **lowers** goal progress (`modules/goals/public.py:519-525`). E3 "(task conflict)" has no message. |
| UC-AUT-10 Change password | Yes | **Partly (worse)** | Testable: new ≥ 12, must differ, 429, CSRF. **Missing:** current-password check and "The current password is incorrect." (`core/auth/routes.py:670-671`, `locales/account.json:30`); confirmation match "The passwords do not match." and submit enable rule (`web/account/change-password-dialog.tsx:71-73`); max 128; success "Password changed. Other sessions were signed out." (`locales/account.json:29`); 429 text (`:31`); 401 on expired session (hidden). **Misleading:** "creates or deletes the Sign-in Session" does not say that all sessions end and this one is re-issued. |

Blockers common to all pages: undetermined actors; API strings instead of UI messages; templates ("Mark {title} {state}", "Expected revision {expected_revision}…"); raw code conditions; "No calculation logic is specified" where the formula is one line; test expected results "the postconditions hold" / "; no data changed" (17 of 52 rows).

## H. The 10 most important remaining gaps

1. **Internal checks classification per entry point.** Classify each guard by whether the use case's caller can reach it, not by the helper it lives in: restore "Goal link is missing or foreign" on create/update task, "goal not found" on update goal/accept plan/delete goal, 401 on change password; drop idempotency steps 5-6 from Create task. `modules/tasks/public.py:410, 459-464, 582-588`, `modules/goals/public.py:400-401`, `core/auth/routes.py:487-492`
2. **Calculations.** Replace the 17 empty "No calculation logic" lines with the one-line formulas (goal progress, `completed_at`, login backoff, deleted milestone counts as incomplete). `modules/goals/public.py:296-302, 519-528`, `modules/tasks/public.py:438, 515-522`, `core/auth/routes.py:225-227`
3. **Conflict handling end to end.** 409 + `current_revision`; form, list, detail and goal-form recovery texts. `modules/tasks/routes.py:48-55`, `web/tasks/task-form.tsx:265-311`, `web/tasks/task-list.tsx:226-247`, `web/tasks/task-detail.tsx:180`, `web/goals/goal-form.tsx:95-131`
4. **Task status and completion.** done ↔ `completed_at`; default `inbox` vs form `todo`; "status cannot be cleared". `modules/tasks/models.py:48`, `modules/tasks/schemas.py:20, 74-75`, `web/tasks/task-form.tsx:248`
5. **Change password.** Current-password check and message, confirmation match, max 128, success/429 texts, 401. `core/auth/routes.py:650-695`, `web/account/change-password-dialog.tsx:25-73`, `locales/account.json:27-31`
6. **Login.** Origin 403; per-address only (fix step 6); backoff on failure only; counters cleared on success; omitted identifier = account 1; 503 busy; session lifetime; remove "12 to 128". `core/auth/routes.py:148-231, 311-332, 352-385, 411`
7. **Permission meaning.** Owner role, 403 "Workspace owner required", admin read-only, module gate. `core/workspaces/dependencies.py:158-168, 228-245`, `modules/tasks/routes.py:29-30`, `web/tasks/task-list.tsx:184`
8. **Goal lifecycle, progress and delete effects.** Status set freely; manual progress; delete detaches tasks (revision +1) and hard-deletes. `modules/goals/public.py:571-573, 701-714, 824-829`, `modules/tasks/public.py:968-994`
9. **Accept plan outcome.** Replay checked first; goal effects; confirm dialog and receipt; correct proposal messages (E13). `modules/goals/public.py:1053-1102`, `modules/goals/schemas.py:194-195`, `web/goals/proposal-review.tsx`
10. **Account-deletion lifecycle pages and actor vocabulary.** Real phase sequence, terminal `succeeded`, retry after 1 minute, receipt expiry; replace "User (not determined)" and "External client" with the owner on web-driven use cases. `core/auth/deletion_cleanup.py:201-238`, `core/auth/deletion_worker.py:53-57, 85-86, 151, 174-183`

## I. Judgement: what static analysis can still fix, and what it cannot

Most remaining W and much of the new V are reachable by plain static analysis of this codebase. (1) **Per-call-site reachability** of guards: argument values at each call (`idempotency_key` omitted on `create_task`, `[locator, requested]` passed through `sorted({...})` so ≤ 2 distinct goals, `[task_id]` passed to `linked_task_completion`, `dict.fromkeys` before the "repeat a task link" check, `linked ∩ prior` for historical links) are visible as constants and simple set operations at the call site; the tool already decided reachability once (the "Internal checks" line) but decided it per helper, which is why a user-supplied `goal_id` reaching `lock_owned_goal_links` was labelled internal. (2) **Evaluation order and the message that wins**: Pydantic validators run before service code (`title cannot be cleared`, `status cannot be cleared`, the proposal due-XOR message), and `_call` maps `ValueError`/`TaskMissing`/`TaskConflict` to 422/404/409 with `current_revision`; both are static. (3) **Client payloads and UI texts**: the list toggle sends `{status: done|todo}`, the form always sends every field and blocks blank titles and offsetless instants, and `ownerFailureKey` maps 404/401/403 to locale keys; all are static reads of TS call sites and `locales/*.json`. (4) **One-line formulas** (progress, `completed_at`, backoff) and **string-literal state machines** (deletion phases in the `deletion_cleanup` dispatcher, `succeeded` excluded at `deletion_worker.py:85`) can be rendered rather than left as "No calculation logic" or "any → X". What the code does not give, or needs more than local analysis: who the actor is and why the feature exists (owner vs "external client", "AI-proposed"); whether a counter-exhaustion guard at 2^53 deserves a test; race-only conflicts ("Task link changed during update"); and **cross-function invariants** that need whole-program data-flow (a task's goal always exists because goal delete detaches tasks first; a new task can never be a milestone, so "may update the goal" on create is practically dead; a deleted milestone task keeps its milestone and lowers progress through the JSON milestone list). Those last cases require the tool to follow data through stored JSON and across modules, which it does not do today.

---

## A. Detail: task pages

### A1. F: Owner task and goal management (`fn-feature--cap-81273fd8.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Owners create, view, search, edit, complete, delete tasks | C | `modules/tasks/routes.py:63-195` | NEAR |
| 5 | Manage strategic goals so each task can be tied to a purpose | C | | NEAR |
| 5 | "accepts an **AI-proposed** plan" | U | E3 | NEAR |
| 5 | Mark a task's state from the list, under revision control | C | | NEAR |
| 5 | Before edit/delete the system checks the task has not changed | C | `modules/tasks/public.py:548-566, 817-822` | WRONG |
| 5 | Delete removes from live views, keeps history | C | `:829-832` | WRONG |
| 5 | Description ≤ 10000 | C | | OK |
| 9 | Who uses: User | V | | NONE |
| 15-20 | 6 use-case rows | C x6 | | OK x6 |
| 29-31 | UC-TAS-06 Goal "not stated", Actors, Trigger | V x3 | | NEAR x2, WRONG |
| 36 | Requires observer read | C | `modules/tasks/routes.py:66, 140` | OK |
| 40 | Step 1 "['Review current task', 'fetch tasks']" | W | N15d | WRONG |
| 41, 43 | Offset rule; IANA rule | C x2 | | OK x2 |
| 42, 44 | "validates the request"; "checks a condition" | V x2 | | OK x2 |
| 48 | Shows "instant filters must include…" | W | "Invalid task filters" (`modules/tasks/routes.py:99-107`) | OK |
| 49 | IANA message | C | | OK |
| 50 | "(task missing)" | V | | OK |
| 54-64 | BR-TAS-01 (cursor, now right), 04, 11, 15, 17, 41 | C x6 | 41 cites delete/update lines | OK x5, NEAR |
| 56, 58, 59 | BR-TAS-05, 12 duplicates; 13 "value limit" | V x3 | | OK x3 |
| 63 | BR-TAS-48 message | W | as line 48 | OK |
| 64 | BR-TAS-49 "(condition: ZoneInfo(...) raises …)" | V | raw code condition (round four C) | OK |
| 68 | Screen Task list | C | | OK |
| 80-81 | Screens table x2 | C x2 | | NONE, OK |
| 85 | Data Task | C | | OK |
| **Totals** | **41** | **C 26, W 3, U 1, V 11** | | **OK 28, NEAR 7, WRONG 4, NONE 2** |

### A2. R: Owner task and goal management (`fn-rules--cap-81273fd8.md`, 60 rules)

| Rule | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-TAS-01, 02, 03, 04, 06, 07, 11, 15, 17, 18, 19, 22, 24, 25, 26, 27, 28, 31, 32, 35, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 50, 51, 52 | C x34 | 26 fixed (direction); 32 now worded (`modules/goals/public.py:930-938`); 50 now readable and reachable on create/update; 51 now the correct `completed_at` rule (`modules/tasks/public.py:628-629`) | OK x34 |
| BR-TAS-05, 12, 14, 20, 21 | V x5 | duplicates | OK x5 |
| BR-TAS-08 "Goal expected revision ≥ 1" | V | task revision with goal label | NEAR |
| BR-TAS-09, 13, 16 "has a value limit" | V x3 | | OK x3 |
| BR-TAS-10, 23, 36 | V x3 | idempotency (accept-plan internal) | OK x3 |
| BR-TAS-29, 30, 33 | V x3 | internal bounds | OK x3 |
| BR-TAS-34 "could not be worded" | V | was W (N11) | OK |
| BR-TAS-49 raw condition | V | | OK |
| BR-TAS-53 "any state to datetime.now(UTC)" | V | | OK |
| BR-TAS-54…60 "No calculation logic is specified" | V x7 | 54/59/60 were W (invented states, BR-TAS-60) | NEAR x7 |
| BR-TAS-48 | W | N15b | OK |
| **Totals** | **60: C 34, W 1, U 0, V 25** | | **OK 52, NEAR 8** |

### A3. UC-TAS-02 Create task (`fn-uc--UC-TAS-02.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8, 9 | Goal "The system creates Task."; Actors | V x2 | | NEAR x2 |
| 10, 20 | Trigger and step 1 submits Task form | C x2 | `web/tasks/task-form.tsx:284-288` | WRONG x2 |
| 11 | "Side effects (conditional): Goal" | W | E7 | WRONG |
| 16 | Requires workspace write | C | `modules/tasks/routes.py:122` | OK |
| 21 | Due XOR | C | | OK |
| 22 | `due_at` offset and ≤ 100 unique entities | C | entities at `modules/tasks/schemas.py:39-40`, cites 19/31 | NEAR |
| 23 | Reads the linked Goal | C | `modules/tasks/public.py:459-461` | OK |
| 24, 25 | Idempotency scope; occupied ID (no qualifier) | **W x2** | new E-2 | OK x2 |
| 26, 27, 28 | `completed_at`; creates; goal progress | C x3 | | OK x3 |
| 29 | "may update the Goal" | W | E7 | OK |
| 33, 34, 35 | E1 XOR; E2 entities; E3 inactive goal | C x3 | | OK x3 |
| 36, 37 | E4, E5 "(only when …)" | V x2 | | OK x2 |
| 38 | Internal checks incl. BR-TAS-50 | **W** | new E-1a | NEAR |
| 42 | Post: creates Task | C | | OK |
| 43 | Post: may update Goal | W | E7 | OK |
| 51-65 | BR-TAS-02, 03, 06, 18, 24, 39, 50 | C x7 | 50 reachable here | OK x7 |
| 47 | BR-GEN-49 raw condition | V | | OK |
| 48, 60, 61, 62 | BR-GEN-56, TAS-25, 29, 30 (labelled internal) | V x4 | round-four strict reading: W | OK x4 |
| 54 | BR-TAS-10 unqualified | W | never runs on create | OK |
| 55, 57, 58, 63 | BR-TAS-14, 20 duplicates; 23, 36 qualified | V x4 | | OK x4 |
| 49, 50, 66 | BR-GOA-23, GOA-24, TAS-54 "No calculation logic" | V x3 | | NEAR x3 |
| 70 | Screen Task form | C | | WRONG |
| **Totals** | **44** | **C 21, W 7, U 0, V 16** | | **OK 33, NEAR 7, WRONG 4** |

### A4. UC-TAS-03 Delete task (`fn-uc--UC-TAS-03.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal "Remove a task from live views while keeping its history, after confirming it has not changed" | C | fixed (round-four #15) | NEAR |
| 9 | Actors | V | | NEAR |
| 10, 20 | Trigger and step 1 "Delete task" on Task detail | C x2 | confirm dialog skipped | WRONG x2 |
| 11 | "Side effects (conditional): Goal" | C | | WRONG |
| 16 | Requires workspace write | C | `modules/tasks/routes.py:180` | OK |
| 21 | "…and that the goal reference is valid" | V | no goal check at `:795-802` | OK |
| 22-28 | Locks goal; re-check; revision; marks deleted; `deleted_at` keeps status/completion; recalculates + revision +1; may update goal | C x7 | `modules/tasks/public.py:803-846` | OK x7 |
| 32, 33, 35 | E1 missing (direction right); E2 missing; E4 exhausted | C x3 | | OK x3 |
| 34 | E3 "(task conflict)" | V | | OK |
| 36 | Internal checks | V | TAS-25 reachable in principle | NEAR |
| 40-42 | Post x3 | C x3 | | OK x3 |
| 49, 51, 52, 55, 56, 57 | BR-TAS-07, 25, 26, 41, 45, 46 | C x6 | | OK x6 |
| 46, 53, 54, 58 | BR-GEN-56, TAS-29, 30, 50 (labelled internal) | V x4 | round-four strict: W x3 (50 was V) | OK x4 |
| 50 | BR-TAS-08 "Goal expected revision" | V | | NEAR |
| 59 | BR-TAS-53 | V | | OK |
| 47, 48, 60 | BR-GOA-23, GOA-24, TAS-60 "No calculation logic" | V x3 | 60 was W | NEAR x3 |
| 64 | Screen Task detail | C | | WRONG |
| **Totals** | **38** | **C 25, W 0, U 0, V 13** | | **OK 27, NEAR 7, WRONG 4** |

### A5. UC-TAS-04 Mark task state (`fn-uc--UC-TAS-04.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal "mark … with a chosen state" | V | the list sends only done/todo | NEAR |
| 9 | Actors | V | | NEAR |
| 10, 20 | Trigger and step 1 "Mark {title} {state}" | V x2 | raw template | WRONG x2 |
| 11 | "Side effects (conditional): Goal" | C | | WRONG |
| 16 | Requires workspace write | C | `modules/tasks/routes.py:159` | OK |
| 21, 23-29 | Non-empty patch; reads goal; exists; due XOR; `completed_at`; updates; progress; may update goal | C x8 | `modules/tasks/public.py:578-655` | OK x8 |
| 22 | "checks the incoming request" | V | | OK |
| 33-43 | E1 empty; E2, E3 missing; E4 link changed; E5 stale; E6 exhausted; E7 due XOR; E8 active goal; E9 entities; E10 title cleared; E11 `completed_at` | C x11 | E10 cites dead `public.py:626-627` | OK x10, NEAR |
| 44 | Internal checks incl. TAS-50 | **W** | endpoint re-link (E-1a) | NEAR |
| 48-49 | Post x2 | C x2 | | OK x2 |
| BR | GEN-33, TAS-19, 24, 25, 35, 40, 41, 43, 44, 46, 50, 51 | C x12 | GEN-33 NEAR | OK x11, NEAR |
| BR | GEN-49 raw; GEN-56, TAS-29, 30 internal; TAS-09; TAS-21 dup; TAS-34 "could not be worded" | V x7 | | OK x7 |
| BR | GOA-23, GOA-24, TAS-59 "No calculation logic" | V x3 | 59 was W | NEAR x3 |
| 78 | Screen Task list | C | | OK |
| **Totals** | **52** | **C 36, W 1, U 0, V 15** | | **OK 41, NEAR 8, WRONG 3** |

### A6. UC-TAS-05 Update task from task form (`fn-uc--UC-TAS-05.md`)

Same body as A5. Differences in classing: Goal "The system updates Task." V; Trigger and step 1 "submits Task form" C x2 (WRONG x2); E10 "If the title is cleared" C (NEAR; round-four #10 fixed); E12 Internal checks **W** (form sends free-text `goal_id`); Screen Task form C (WRONG).
**Totals: 52: C 38, W 1, U 0, V 13. Cite OK 40, NEAR 8, WRONG 4.**

### A7. Test scenarios (`fn-tests--cap-81273fd8.md`, 52 rows x 2 = 104)

| Rows | Class | Evidence / note | Cite |
|---|---|---|---|
| 6 main-flow cells "the postconditions hold"; 8 cells "; no data changed" with no message (03-02/03/04, 04-03/04, 05-03/04) | V x14 | | NEAR x14 |
| 01-04 manifest > 100; 01-16, 02-05, 02-06 "(only when …)" | V x3 + (01-16 counted in) | invariant / idempotency | NEAR |
| Cells with a correct, reachable message: 03-05; 04-02, 04-05…04-12; 05-02, 05-05…05-12; 01-02, 01-03, 01-05…01-13; 02-02, 02-03, 02-04 | C x33 | | NEAR x33 |
| 01-14 "due_date and due_at are mutually exclusive" | W | proposal message wins (`modules/goals/schemas.py:194-195`) | NEAR |
| 01-15 "goal_id must identify an active goal" | W | status checked first (`modules/goals/public.py:1016-1019`) | NEAR |
| Coverage "—" although tests exist: 02-01 (`tests/unit/modules/tasks/test_schemas.py:28`), 02-02 (`:57`), 04-02/05-02 (`:96`), 04-08/05-08 (`:113`), 04-11/05-11 (`:103`), 01-02 (`tests/unit/modules/goals/test_schemas.py:136`), 01-14 (`:149`), 06-01 (`tests/unit/modules/tasks/test_scope.py:65`) | W x11 | | NONE x11 |
| Other 41 coverage cells "—" | C x41 | | NONE x41 |
| **Totals** | **104: C 74, W 13, U 0, V 17** | | **NEAR 52, NONE 52** |

The 14 unreachable-guard rows of round four are gone. Still no scenario for status/completion, list views, permissions, the 409 recovery UI, the delete confirm dialog, or "unknown goal ID".

## B. Detail: goal pages

### B1. F: Goal and task management for owners (`fn-feature--cap-3f0d8680.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Create, list, view, edit, delete goals and tasks | C | | NEAR |
| 5 | Goal with milestones and entities; progress calculated on save | C | not when manual | NEAR |
| 5 | "reviewing plans proposed by **AI**" | U | E3 | WRONG |
| 5 | View and search goals | C | | NEAR |
| 5 | "removed once it passes the revision and linked-task checks" | V | detaching not said | WRONG |
| 5 | Goals can be updated | C | | NEAR |
| 5 | Task updates checked for revision conflicts | C | | WRONG |
| 5 | Proposed tasks must pass a custom check | V | `web/goals/proposal-review.tsx:304-308` | OK |
| 5 | Goal title 1-500; ≤ 100 milestones; milestone title ≤ 500; progress 0-100 | C x4 | `modules/goals/schemas.py:33, 37`, `modules/goals/models.py:58`, `web/goals/goal-form.tsx:55, 85-87` | OK x4 |
| 9 | Who uses: User | V | | NONE |
| 15-17, 19 | Rows GOA-02, 03, 01, 04 | C x4 | | OK x4 |
| 18 | Row GOA-05 "View/Search Goal" | V | it is "Load current goal" | OK |
| 28-30, 39 | UC-GOA-05 Goal, Actors, Trigger, step 1 | V x4 | | NEAR x2, WRONG x2 |
| 35, 41, 46, 52 | Observer read; recalculates progress; "(goal missing)"; BR-GOA-12 | C x4 | | OK x4 |
| 47 | Internal checks: BR-GEN-56 | C | was W (shown message) | OK |
| 40, 42 | "checks a condition"; lookup rule step | V x2 | | OK x2 |
| 51 | BR-GEN-56 | V | | OK |
| 53 | BR-GOA-24 "No calculation logic" | V | was W | NEAR |
| 57 | Screen "Action refresh current goal" | V | | WRONG |
| 72, 73 | UC-GOA-04 Goal, Actors | V x2 | | NEAR x2 |
| 74, 83, 98 | Trigger, step 1, screen Goal list | C x3 | | WRONG x3 |
| 79, 84, 89 | Observer read; recalculates progress; Internal checks GEN-56 | C x3 | 89 was W | OK x3 |
| 85, 93 | Lookup step; BR-GEN-56 | V x2 | | OK x2 |
| 94 | BR-GOA-24 | V | | NEAR |
| 110-115 | Screens table (5 C, 1 V) | C x5, V | | OK (Task list), NONE x5 |
| 119-120 | Data Goal, Task | C x2 | | OK x2 |
| **Totals** | **51** | **C 31, W 0, U 1, V 19** | | **OK 26, NEAR 10, WRONG 9, NONE 6** |

### B2. R: Goal and task management for owners (`fn-rules--cap-3f0d8680.md`, 25 rules)

| Rule | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-GOA-01, 02, 04, 06, 07, 09, 10, 11, 12, 13, 14, 15, 16, 17, 20, 21, 25 | C x17 | | OK x17 |
| BR-GOA-22 status cannot be cleared | C | schema fires first (`modules/goals/schemas.py:86-87`) | NEAR |
| BR-GOA-03, 08 | V x2 | duplicates | OK x2 |
| BR-GOA-05 | V | | OK |
| BR-GOA-19 | V | direction now right; cannot fire (`modules/goals/public.py:622`) | OK |
| BR-GOA-23, 24 "No calculation logic" | V x2 | 24 was W | NEAR x2 |
| BR-GOA-18 "…or lists the same task more than once" | W | N10 | OK |
| **Totals** | **25: C 18, W 1, U 0, V 6** | | **OK 22, NEAR 3** |

### B3. UC-GOA-01 Create owner goal (`fn-uc--UC-GOA-01.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal (milestones, entities, progress on save) | C | now a real sentence | NEAR |
| 9 | Actors | V | | NEAR |
| 10 | Trigger "on the screen" | C | `web/goals/goal-form.tsx:320` | WRONG |
| 15 | Requires workspace write | C | `modules/goals/routes.py:90` | OK |
| 19 | Step 1 | C | | NEAR |
| 20, 23, 24, 25 | Unique milestone IDs; ≤ 100 references; saves; progress | C x4 | | OK x4 |
| 21 | "checks the goal creation request" | V | | OK |
| 22 | "does not link tasks that do not exist yet" | **W** | new E-3 (regression) | OK |
| 29-32 | E1-E4 | C x4 | | OK x4 |
| 36 | Post | C | | OK |
| 41-47 | BR-GOA-03, 04, 06, 09, 16, 17 | C x6 | | OK x6 |
| 40 | BR-GEN-49 raw condition | V | | OK |
| 44 | BR-GOA-08 duplicate | V | | OK |
| 48 | BR-GOA-24 | V | was W | NEAR |
| **Totals** | **25: C 19, W 1, U 0, V 5** | | | **OK 20, NEAR 4, WRONG 1** |

### B4. UC-GOA-03 Update goal (`fn-uc--UC-GOA-03.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8, 9 | Goal "The system updates Goal."; Actors | V x2 | | NEAR x2 |
| 10, 19 | Trigger and step 1 "Edit goal" | C x2 | | WRONG x2 |
| 15 | Requires workspace write | C | `modules/goals/routes.py:127` | OK |
| 20, 22-25 | Empty patch; stale; exhausted; progress; save | C x5 | | OK x5 |
| 21 | "well formed" | V | | OK |
| 29, 36, 37, 38 | E1 empty; milestone links; 100 references; entities | C x4 | | OK x4 |
| 32, 33 | Title / status cannot be cleared | C x2 | dead lines; schema first | NEAR x2 |
| 30, 31 | "(goal conflict)" x2 | V x2 | | OK x2 |
| 34 | "…or repeat a task link" | W | N10 | OK |
| 35 | Historical links | V | cannot fire | OK |
| 39 | Internal checks: GEN-56, GEN-72 | **W** | new E-1b | NEAR |
| 43 | Post | C | | OK |
| 47, 50-53, 56-58, 61 | BR-GEN-33, GEN-72, GOA-11, 14, 15, 20, 21, 22, TAS-08 | C x9 | GEN-33, GOA-22, TAS-08 NEAR | OK x6, NEAR x3 |
| 48, 49, 55 | BR-GEN-49 raw; GEN-56; GOA-19 | V x3 | | OK x3 |
| 59, 60 | BR-GOA-23, 24 | V x2 | | NEAR x2 |
| 54 | BR-GOA-18 | W | | OK |
| 65 | Screen Goal detail | C | | WRONG |
| **Totals** | **39: C 25, W 3, U 0, V 11** | | | **OK 26, NEAR 10, WRONG 3** |

### B5. UC-TAS-01 Accept plan proposal to create goal tasks (`fn-uc--UC-TAS-01.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal "The system creates Task." | V | AI wording gone (was U) | NEAR |
| 9, 14 | Actors; "+1 more" note | V x2 | | NEAR x2 |
| 10, 22 | Trigger and step 1 | C x2 | confirm dialog skipped | WRONG x2 |
| 11 | "Side effects (conditional): Task" | V | E8 | WRONG |
| 18 | Requires workspace write | C | `modules/goals/routes.py:171` | OK |
| 23, 25, 26, 28, 29, 30 | Proposal offset; goal exists; ≤ 100 entities; `completed_at`; creates; progress | C x6 | | OK x6 |
| 27 | Task-level offset and ≤ 100 entities | C | | NEAR |
| 24 | "validates the incoming request" | V | | OK |
| 34, 35, 37-45 | Offset; different content; inactive; stale; exhausted; 1000; 100 refs; task_index; milestone ID; 100 entities; canonical | C x11 | | OK x11 |
| 36 | Manifest > 100 | V | invariant | OK |
| 46 | E13 task due-XOR message | **W** | new E-4 | WRONG |
| 47 | Active-goal message | V | unreachable | OK |
| 48 | Idempotency "(only when …)" | V | | OK |
| 49 | Internal checks: GEN-72 | **W** | new E-1b | NEAR |
| 53 | Post | C | incomplete (E8) | OK |
| 57-83 | BR-GEN-72, TAS-02, 03, 06, 18, 25, 27, 28, 31, 32, 37, 38, 42, 47, 52 | C x15 | | OK x15 |
| 57-83 | BR-GEN-49 raw, TAS-10, 14, 16, 20, 23, 24, 33, 36 | V x9 | | OK x9 |
| 59, 83 | BR-GOA-24, TAS-54 | V x2 | | NEAR x2 |
| 79 | BR-TAS-39 | W | N15c | OK |
| 87 | Screen | C | | WRONG |
| 95 | Open question "+1 more" | V | | NEAR |
| **Totals** | **61: C 38, W 3, U 0, V 20** | | | **OK 48, NEAR 8, WRONG 5** |

## C2. Detail: auth pages

### C2.1 F: Account authentication and session management (`fn-feature--cap-fc749882.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Users sign in with a password or Google | C | cites change-password dialog / revoke | WRONG |
| 5 | "**External clients** sign in with an identifier and password" | W | E2 (new sentence) | OK |
| 5 | Owners reauthenticate before sensitive actions | C | `core/auth/routes.py:630` | OK |
| 5 | Password sign-in starts a session | C | | OK |
| 5 | Google start "either to log in or to enroll through an invitation" | V | omits `link` (`core/auth/routes.py:718-734`) | OK |
| 5 | "Clients can confirm that their session is still valid" | C | neutral now (was W) | OK |
| 5 | "…Google sign-in status of their authenticated session" | V | anonymous callers get `configured` too (`:615-625`) | OK |
| 5 | Signing out ends the session | C | | OK |
| 5 | Link or unlink Google | C | cites dialog/revoke | WRONG |
| 5 | Unlink only when valid and a password remains | C | omits 5-minute reauth (`:1142`) | OK |
| 5 | Review sessions, end one or all others | C | API only | NONE |
| 5 | Reauthenticate records recent authentication | C | cites dialog/revoke | WRONG |
| 5 | "Changing the password creates and removes sign-in sessions" | V | | NEAR |
| 5 | Identifier ≤ 320; login password ≥ 1; reauth 1-128; new ≥ 12; invitation token 40-256 | C x5 | | OK x5 |
| 5 | "In short … users and external clients …" | V | | NEAR |
| 9 | Who uses: User | V | | NONE |
| 15, 23, 24 | Rows AUT-09, AUT-08 (no web caller), AUT-10 | C x3 | | OK x3 |
| 16-22 | Rows AUT-03, 01, 02, 04, 05, 06, 07 "External client" | W x7 | web callers: `apps/web/src/core/session.ts:18`, `apps/web/src/app/(public)/login/page.tsx:278, 300`, `web/account/google-link.tsx:110-133`, `apps/web/src/core/app-shell/use-shell-session.ts:117` | OK x7 |
| 30 | Screen Change password dialog | C | | OK |
| 34-35 | Data Sign-in Session, Account Owner | C x2 | | OK x2 |
| 36 | Data "identity" | V | | NONE |
| **Totals** | **34** | **C 20, W 8, U 0, V 6** | | **OK 26, NEAR 2, WRONG 3, NONE 3** |

### C2.2 R: Account authentication and session management (`fn-rules--cap-fc749882.md`, 34 rules)

| Rule | Class | Evidence / note |
|---|---|---|
| BR-AUT-01, 02, 04, 06, 07, 10, 12, 13, 15, 18, 19, 20, 21, 22, 23, 24, 25, 27, 30, 32, 33 | C x21 | 19 fixed ("positive remaining time", `core/auth/routes.py:195-205`) |
| BR-AUT-03, 08 | V x2 | duplicates |
| BR-AUT-05, 09, 14, 16, 17, 28 | V x6 | as round four |
| BR-AUT-11, 26, 29, 31 | V x4 | raw "(only when …)" conditions (round four C) |
| BR-AUT-34 | V | "No calculation logic" |
| **Totals** | **34: C 21, W 0, U 0, V 13**. Cite: **OK 33, NEAR 1** |

### C2.3 UC-AUT-05 Authenticate external client login with password (`fn-uc--UC-AUT-05.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal (sign in with identifier and password) | C | "external client" wording counted under Actors | NEAR |
| 9 | Actors "External client" | W | E2 | WRONG |
| 10 | Trigger POST /login | C | | OK |
| 15 | Step 1 | C | | NEAR |
| 16, 18, 19, 21, 22 | Identifier/password lengths; CSRF present; expiry window; reads owner; creates session | C x5 | | OK x5 |
| 17 | "well formed" | V | | OK |
| 20 | Step 6 "for the address and globally" | W | N6 | OK |
| 23 | Backoff as main-flow step 9 | W | failure path only (`core/auth/routes.py:218-227, 327`) | OK |
| 27-31 | CSRF not configured; 429 per address / non-login global (fixed); lockout 429; incorrect x2 | C x5 | | OK x5 |
| 32 | "Password must contain 12 to 128" | W | N2 | WRONG |
| 33 | Internal checks GEN-36, 55, 64 | C | surface as the listed 401 | NEAR |
| 37 | Post | C | | OK |
| 41-57 | BR-AUT-01, 07, 13, 19, 27, GEN-50, 57, 62, 64, 70, 83, 85 | C x12 | | OK x12 |
| 46, 47, 48, 50, 55 | BR-AUT-34; GEN-01; GEN-36 "could not be worded"; GEN-55 (internal); GEN-82 | V x5 | GEN-55 was W | NEAR, OK x4 |
| **Totals** | **37: C 27, W 4, U 0, V 6** | | | **OK 31, NEAR 4, WRONG 2** |

### C2.4 UC-AUT-10 Change account password (`fn-uc--UC-AUT-10.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal "The system creates/deletes Sign-in Session." | V | regressed (E-7) | NEAR |
| 9 | Actors | V | | NEAR |
| 10, 19 | Trigger and step 1 | C x2 | | NEAR x2 |
| 15 | Requires account write | C | `core/auth/routes.py:655` | OK |
| 20 | "checks the password change request" | V | | OK |
| 21 | Attempts per address and globally | C | action `reauthenticate` has the global cap (`:666, 168`) | OK |
| 22-24 | Reads owner; CSRF; must differ | C x3 | | OK x3 |
| 25 | "creates or deletes the Sign-in Session" | V | | OK |
| 29-32 | 429; CSRF invalid; not configured; same password | C x4 | | OK x4 |
| 33 | Internal checks incl. GEN-42/64 | **W** | new E-1c | NEAR |
| 37 | Post "creates or deletes" | V | | OK |
| 41, 43, 46-48, 50-53 | BR-AUT-04, 33, GEN-42, 45, 50, 57, 62, 64, 70 | C x9 | | OK x9 |
| 42, 44, 45, 49 | BR-AUT-05; GEN-01; GEN-36 "could not be worded"; GEN-55 (internal, was W) | V x4 | | OK x4 |
| 57 | Screen | C | | OK |
| **Totals** | **31: C 21, W 1, U 0, V 9** | | | **OK 26, NEAR 5** |

## L. Detail: lifecycle group

| Page | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| Task | Purpose | V | | OK |
| Task | 6 states incl. "inbox (initial)" | C x6 | `modules/tasks/schemas.py:9, 20` | OK x2, NONE x4 |
| Task | "The server accepts any of the states above … in Mark, Update" | C | `modules/tasks/public.py:508` | OK |
| Task | "A screen may offer fewer values." | V | | OK |
| Task | "Mark task state sends: done, todo." | C | `web/tasks/task-list.tsx:349` | NEAR |
| Task | "Restrictions are listed under …" | V | | OK |
| Task | BR-TAS-51 | C | fixed | OK |
| Goal | Purpose | V | | OK |
| Goal | 4 states incl. "active (initial)" | C x4 | `modules/goals/schemas.py:12, 39` | OK x2, NONE x2 |
| Goal | BR-GOA-22; BR-TAS-52 | C x2 | BR-GOA-24 (W) removed | NEAR, OK |
| Owner | Purpose | V | | OK |
| Owner | active (initial), disabled | C x2 | `core/auth/models.py:30` | OK x2 |
| Owner | "from any state to disabled when account deletion is accepted" | V | only active accounts can request (`core/auth/deletion_routes.py:115-127`) | OK |
| Owner | "A disabled Account Owner can move to active" | C | account 1 only, not said | OK |
| Owner | "Taken together … two state changes" | V | duplicate | OK |
| Owner | BR-ACC-16, BR-GEN-64, BR-GEN-65 | C x3 | | OK x3 |
| Owner | Diagram `[*] --> active`, `disabled --> active` | C x2 | | NONE x2 |
| Owner | Diagram `ANY --> disabled` | V | | NONE |
| Deletion phase | Purpose | V | | OK |
| Deletion phase | States: only "complete" | W | `core/auth/deletion_cleanup.py:201-238` | OK |
| Deletion phase | "move to complete from any earlier state" | W | only after `verify` (`:178`) | OK |
| Deletion phase | "describe no other state changes … the only transition that can be confirmed" | W | | OK |
| Deletion phase | BR-ACC-35 | V | internal checkpoint guard | OK |
| Deletion phase | Diagram `[*] --> queued` | C | `core/auth/deletion_routes.py:122` | NONE |
| Deletion phase | Diagram `ANY --> complete` | W | | NONE |
| Deletion status | Purpose | V | | OK |
| Deletion status | failed, queued (initial), running, succeeded | C x4 | `core/auth/deletion_models.py:20, 35` | OK x2, NONE x2 |
| Deletion status | "moves to running from any prior state" | V | queued/failed only; `succeeded` excluded (`core/auth/deletion_worker.py:85-86`) | OK |
| Deletion status | queued → failed; running → failed | C x2 | `:130-136` | OK x2 |
| Deletion status | BR-ACC-35 (now worded) | V | internal | OK |
| Deletion status | Diagram `[*] --> queued`, `queued --> failed`, `running --> failed` | C x3 | | NONE x3 |
| Deletion status | Diagram `ANY --> running`, `ANY --> succeeded` | W x2 | | NONE x2 |
| **Totals** | **52: C 33, W 6, U 0, V 13** | | | **OK 32, NEAR 2, NONE 18** |

## M. Detail: catch-all sample (`fn-rules--cap-gen.md`, 40 of 88)

| Rules | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-GEN-01, 07, 12, 16, 18, 25, 27, 29, 34, 40, 42, 45, 47, 53, 58, 60, 62, 64, 67, 69, 71, 73, 78, 84 | C x24 | 40 now right (last password check ≤ 5 min, `core/auth/routes.py:425-430`); 73 now has its condition (`modules/goals/seed.py:24-25`) | OK x24 |
| BR-GEN-03, 05, 14, 23, 82, 86 "custom check / required format / value limit" | V x6 | | OK x6 |
| BR-GEN-09 "DueInstantOffsetRequired" | V | raw key | NEAR |
| BR-GEN-20 "Password must contain 12 to 128" | V | unscoped | OK |
| BR-GEN-31 "A session digest is required" | V | | OK |
| BR-GEN-36 "could not be worded" | V | was C (E-6) | OK |
| BR-GEN-38 no condition | V | was C (E-6) | OK |
| BR-GEN-49, 51 raw conditions | V x2 | were C (method) | OK x2 |
| BR-GEN-56, 75 | V x2 | internal guards | OK x2 |
| BR-GEN-80 "No calculation logic" | V | was U | NEAR |
| **Totals** | **40: C 24, W 0, U 0, V 16** | | **OK 38, NEAR 2** |

The catch-all is still accurate and still low-value: the 24 correct rules are export fences, seed guards and auth internals. It holds 88 rules, as in round four; "Password.mismatch", "DueInstantOffsetRequired", "Type DELETE", BR-GEN-33 and about 35 auth rules are still here instead of on their feature pages.
