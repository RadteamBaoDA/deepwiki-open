# Accuracy audit, round 3: Umwelt-OS slice wiki (functional pages)

## Scope

- **Source checked:** `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c`. Every `file:line` below is repository-relative at that commit. Web paths are shortened: `web/` = `apps/web/src/modules/`, `locales/` = `apps/web/locales/en-us/`.
- **Pages:** the `fn-*.md` files in `slice6-functional_pages/` (18 audited). Round one: `accuracy-audit-slice.md` (`slice3`). Round two: `accuracy-audit-slice-round2.md` (`slice5`).
- **Method:** the same as rounds one and two.
  - Every factual statement is counted, except headings, Confidence lines, Id lines, Traceability tables and "see rules page" link lines.
  - Classes: **C** correct, **W** wrong, **U** unsupported, **V** vague. Citations: **OK**, **NEAR**, **WRONG**, **NONE**.
  - A negative claim is W when the code has the thing. Test rows count as two statements (scenario/expected, coverage). Rule-page "Inconsistency" flags count as their own statement, citation NONE.
  - Internal caller-contract guards a user can never trigger are V. A check listed under a use case whose **server code path** never runs it, or can never trigger it there, is W. As in round two, a server check that does run on the endpoint stays C even when the web form never sends a payload that triggers it (for example the empty-patch check under the list toggle); that UI-unreachability is reported under usefulness, not counted as W.
  - Duplicates of a rule already counted are V. A rule whose text is true but that sits under the wrong use case is C when the text itself is true there (as in round two), W when it cannot happen on that path.
- **Citation convention for the `api.ts` wrapper** (the same outcome as round two, stated explicitly): `api.ts` is NEAR when the statement only names the operation or the actor; it is WRONG when the statement is about a UI element (trigger, step 1, screen), a precondition, a rule or an effect, because that evidence lives in another file.

### Sample, and how it maps to round two

| Round-two page | Round-three page (file) |
|---|---|
| F: Owner task management | same heading (`fn-feature--cap-81273fd8.md`) |
| F: Goal and Task Management | F: Goal and task management (`fn-feature--cap-3f0d8680.md`) |
| F: Account authentication and session management | same (`fn-feature--cap-fc749882.md`) |
| R: tasks / goals / auth | same files `fn-rules--cap-81273fd8.md`, `-3f0d8680.md`, `-fc749882.md` |
| UC-TAS-03 Delete task | UC-TAS-03 Delete task |
| UC-TAS-02 Create task | UC-TAS-02 Create task |
| UC-TAS-04 Update task (traced to the list) | **split in two:** UC-TAS-04 Mark task state (Task list) and UC-TAS-05 Update task (Task form) |
| UC-GOA-03 Update goal | UC-GOA-03 Edit goal |
| UC-GOA-01 Create goal | UC-GOA-01 Create goal |
| UC-TAS-01 Accept plan proposal into goal tasks | UC-TAS-01 Accept plan proposal into tasks |
| UC-AUT-09 Change account password | same |
| UC-AUT-04 Authenticate account owner with password | UC-AUT-04 Sign in user with email and password |
| Lifecycle: Task, Lifecycle: Goal | same files, **byte-identical to round two** (`diff` empty) |
| Test scenarios: Owner task management | same (`fn-tests--cap-81273fd8.md`) |

Also read but not counted: the catch-all `fn-rules--cap-gen.md` (134 rules) and `fn-feature--cap-gen.md`, analysed in section F; `fn-uc--UC-GOA-02.md` (delete goal) for gap evidence.

## C. Totals

### Per page

| Page | R2 Stmts | R2 C / W / U / V | R3 Stmts | R3 C / W / U / V | R3 Cite OK / NEAR / WRONG / NONE |
|---|---|---|---|---|---|
| F: tasks | 48 | 28 / 5 / 0 / 15 | 46 | 30 / 5 / 1 / 10 | 30 / 4 / 8 / 4 |
| F: goals | 49 | 27 / 6 / 0 / 16 | 50 | 30 / 4 / 0 / 16 | 28 / 9 / 8 / 5 |
| F: auth | 25 | 19 / 4 / 0 / 2 | 30 | 19 / 8 / 0 / 3 | 19 / 5 / 3 / 3 |
| R: tasks | 31 | 21 / 3 / 0 / 7 | 41 | 23 / 4 / 0 / 14 | 40 / 1 / 0 / 0 |
| R: goals | 46 | 26 / 8 / 0 / 12 | 21 | 17 / 2 / 0 / 2 | 18 / 2 / 0 / 1 |
| R: auth | 55 | 26 / 7 / 0 / 22 | 32 | 19 / 5 / 0 / 8 | 29 / 0 / 2 / 1 |
| Delete task | 31 | 20 / 3 / 0 / 8 | 26 | 18 / 3 / 0 / 5 | 19 / 1 / 6 / 0 |
| Create task | 46 | 20 / 16 / 0 / 10 | 41 | 18 / 13 / 0 / 10 | 33 / 1 / 7 / 0 |
| Update task, list (R2 one page) | 22 | 14 / 3 / 0 / 5 | 16 | 10 / 2 / 0 / 4 | 11 / 1 / 4 / 0 |
| Update task, form (new) | — | — | 16 | 10 / 2 / 0 / 4 | 10 / 1 / 5 / 0 |
| Edit goal | 39 | 28 / 4 / 0 / 7 | 40 | 31 / 3 / 0 / 6 | 34 / 1 / 5 / 0 |
| Create goal | 24 | 18 / 3 / 0 / 3 | 25 | 21 / 2 / 0 / 2 | 17 / 5 / 3 / 0 |
| Accept plan | 56 | 38 / 3 / 0 / 15 | 58 | 40 / 3 / 0 / 15 | 48 / 5 / 5 / 0 |
| Change password | 31 | 22 / 1 / 0 / 8 | 32 | 27 / 2 / 0 / 3 | 27 / 4 / 1 / 0 |
| Login | 38 | 25 / 7 / 0 / 6 | 38 | 25 / 9 / 0 / 4 | 32 / 3 / 3 / 0 |
| Lifecycle: Task | 3 | 1 / 1 / 0 / 1 | 3 | 1 / 1 / 0 / 1 | 0 / 1 / 0 / 2 |
| Lifecycle: Goal | 3 | 1 / 1 / 0 / 1 | 3 | 1 / 1 / 0 / 1 | 1 / 0 / 0 / 2 |
| Tests: tasks | 86 | 56 / 12 / 0 / 18 | 74 | 47 / 14 / 0 / 13 | 0 / 37 / 0 / 37 |
| **Total** | **633** | **390 / 87 / 0 / 156** | **592** | **387 / 83 / 1 / 121** | **396 / 81 / 60 / 55** |

### Overall, three rounds

| | Pages | Stmts | % correct | % wrong | % unsupported | % vague | Cite OK | NEAR | WRONG | NONE |
|---|---|---|---|---|---|---|---|---|---|---|
| Round 1 | 16 | 299 | 55.9% | 20.7% | 0.7% | 22.7% | 56.2% | 15.1% | 21.1% | 7.7% |
| Round 2 | 17 | 633 | 61.6% | 13.7% | 0.0% | 24.6% | 68.2% | 13.4% | 8.5% | 9.8% |
| Round 3 | 18 | 592 | 65.4% | 14.0% | 0.2% | 20.4% | 66.9% | 13.7% | 10.1% | 9.3% |
| Round 2 without test page | 16 | 547 | 61.1% | 13.7% | 0.0% | 25.2% | — | — | — | — |
| Round 3 without test page | 17 | 518 | 65.6% | 13.3% | 0.2% | 20.8% | — | — | — | — |

**Reading the numbers:**
- **Correct share up 4 points, wrong share flat.** The improvement is in V (24.6% to 20.4%), not in W (83 wrong statements vs 87).
- **Much of the V drop is relocation, not repair.** The three sampled rules pages shrank from 132 to 94 statements, because export, erasure, seed, invariant and many feature rules moved to the un-sampled catch-all `fn-rules--cap-gen.md` (134 rules, section F). On the sampled pages that looks cleaner; the noise still exists one click away, and feature rules are now harder to find.
- **Citations slipped slightly** (WRONG 8.5% to 10.1%): every new "Requires workspace write/read" precondition cites the `api.ts` wrapper.
- **Auth got worse** (F: auth W 4 to 8, login W 7 to 9): a new false "current password 12 to 128" rule, and "External client" is now the actor of every auth use case, including the six the web UI drives.
- **Goals got better:** the 100-character milestone error is gone, the goal rules page lost its task, export and erasure rules, and Create goal / Edit goal are mostly correct check lists.

## D. Status of round-two items

### The 15 new errors of round two

| # | Round-two error | Status | Evidence (round-three page; code) |
|---|---|---|---|
| N1 | Create task lists accept-plan-only and unreachable checks | **PARTLY** | "task cannot be found / conflicts" steps are gone. Steps 4-5 and E4-E5 (idempotency, occupied ID) now say "for a task created from an accepted plan", but still sit in Create task. E6-E8 (> 2 goals, > 100 linked IDs, goal revision exhausted), BR-TAS-07/11/17/19/23/28, BR-GEN-71 and tests 02-05…02-09 remain. Code: `modules/tasks/public.py:448-484, 410-426`, `modules/goals/public.py:497-498, 529-534` |
| N2 | Login "password 12 to 128" | **NEW FORM** | Fixed in the F: auth sign-in sentence and UC-AUT-04 step 2 (now ≥ 1). Still at UC-AUT-04 E7. New: BR-AUT-06/07/08 and F: auth "current password must be between 12 and 128", for login and reauth (see E1 below). `core/auth/schemas.py:62`, `core/auth/google_schemas.py:27` |
| N3 | Milestone titles ≤ 100 characters | **FIXED** | F: goals "at most 100 milestones"; UC-GOA-01 step 3 "at most 100 milestones"; BR-GOA-01/02 are counts. `modules/goals/schemas.py:40`, `modules/goals/models.py:58` |
| N4 | Create task "updates the Goal"; update/delete silent | **STILL THERE (hedged)** | Now "Side effects (conditional): Goal" and "The system **may** update the Goal record" (step 8 and postcondition). Normally nothing is written on create. Update and delete, where the goal really changes, still say nothing. `modules/goals/public.py:519-528`, `modules/tasks/public.py:641-655, 833-846` |
| N5 | "Any request rejected if a linked task revision is exhausted" | **FIXED** | Gone from F: goals; only neutral BR-GEN-49 remains in the catch-all. `modules/tasks/public.py:990-991` |
| N6 | Login attempts checked "across all addresses" | **STILL THERE** | UC-AUT-04 step 6 "per address, globally, and per action". E2 on the same page is correct. `core/auth/routes.py:151-153, 168` |
| N7 | BR-AUT-26/48 presented as sign-in | **FIXED** | Now BR-GEN-62 / BR-GEN-63 / BR-GEN-100, neutral wording, correct branches. `core/auth/public.py:382-383`, `core/auth/routes.py:918-920, 975-979` |
| N8 | BR-GEN-39 inverted (goal missing for active account) | **FIXED** | BR-TAS-18 "when no goal in the active state is found". `modules/goals/public.py:412-421` |
| N9 | BR-AUT-15 "no acting user" inverted | **FIXED** | BR-GEN-47 "Authentication required when the actor is missing" at the inactive-account check. `core/auth/public.py:344-348` |
| N10 | Milestone task "linked more than once" rejected | **STILL THERE** | UC-GOA-03 E7, BR-GOA-15. IDs are de-duplicated first. `modules/goals/public.py:612-614` |
| N11 | "No goal specified" / "no locator … session" | **STILL THERE** | UC-TAS-03 step 2 + E1, BR-TAS-20; BR-TAS-27 on UC-TAS-04 and UC-TAS-05. `modules/tasks/public.py:788-802, 530-544` |
| N12 | Task rules as goal rules; false flags | **PARTLY** | The goal rules page no longer has task, export or erasure rules. A false "Inconsistency" flag moved to BR-GOA-03 (progress 0-100, identical in API, DB and UI: `modules/goals/schemas.py:37`, `modules/goals/models.py:47`, `web/goals/goal-form.tsx:221-222`). |
| N13 | Task title called "Milestone title" | **STILL THERE, spread** | BR-TAS-15/16 (`modules/tasks/schemas.py:49`), BR-GEN-34/37 (`:18`); now also the **goal** title as "Milestone title": BR-GOA-04/05 (`modules/goals/schemas.py:33`), BR-GEN-33 (`modules/goals/models.py:92`). |
| N14 | "The item is marked as complete" | **NEW FORM** | BR-GEN-123 "The state is calculated as complete for the update goal, create goal, accept plan Task, create task, and View/Search Goal operations", on 6 sampled pages. It is a progress percentage (`modules/goals/public.py:296-302`); "create task" does not compute it in the normal case. |
| N15 | Wrong user-visible messages | **PARTLY** | (a) Delete "shows stale_revision": now "rejected (task conflict)", vague but no longer wrong. (b) Instant-filter message: STILL (UC-TAS-06 E1, BR-TAS-37; the route returns "Invalid task filters", `modules/tasks/routes.py:99-107`). (c) Proposal due XOR message: STILL (UC-TAS-01 exception, BR-GEN-99, test 01-15; `modules/goals/schemas.py:194-195`). (d) "view and search" from the task screens: STILL (`web/tasks/task-list.tsx:302`). |

### Remaining gaps

Round two did not number a 10-item gap list. The 10 used here are the nine round-one gaps that round two left open (G1-G9) plus round two's auth item 10 (fragmentation).

| # | Gap | Status | Evidence |
|---|---|---|---|
| G1 | Goal rules page content | **PARTLY (cleaner, still thin)** | 20 rules, noise removed. Still absent: statuses active/completed/paused/cancelled, description/outcome ≤ 10000, `manual_progress` rules, duplicate `entity_ids`. `modules/goals/schemas.py:12, 34-35, 57-58, 88-91` |
| G2 | Edit-task use case | **PARTLY** | UC-TAS-05 Update task exists and is traced to the Task form submit (right element, `web/tasks/task-form.tsx:212-213`, reached from "Edit task" `web/tasks/task-detail.tsx:105, 357-372`). Its body is a copy of the list page: no stale-revision step, no effects, no conflict UX. |
| G3 | Task field validation | **PARTLY (moved)** | Create rules are listed under UC-TAS-02, but as BR-GEN rules. "completed_at only for done" (BR-GEN-113) and "max 2 goals" (BR-GEN-68) exist only in the catch-all, linked from no task page. "title/status cannot be cleared" for tasks is absent (`modules/tasks/schemas.py:72-75`). |
| G4 | Conflict handling | **STILL THERE** | UC-TAS-04/05 have no stale-revision check at all (`modules/tasks/public.py:548-566`). 409 `current_revision` absent (`modules/tasks/routes.py:48-55`). UI recovery absent (`web/tasks/task-form.tsx:117-176`, `web/tasks/task-list.tsx:357-366`, `web/goals/goal-form.tsx:95-131`). "Task link changed during update" only in BR-GEN-102. |
| G5 | Permissions | **PARTLY** | Every task/goal use case now has "Requires workspace write" or "Requires workspace observer read", which name the real FastAPI dependencies (`modules/tasks/routes.py:33-36`). Not explained: owner role, 403 "Workspace owner required", "Admin workspace access is read-only" (`core/workspaces/dependencies.py:167-168, 243-244`), the admin-viewer UI (`web/tasks/task-list.tsx:184`, `web/tasks/task-detail.tsx:357, 405`), the module gate (`modules/tasks/routes.py:29-30`). |
| G6 | Task state rules and side effects | **STILL THERE** | done <-> `completed_at` only as BR-GEN-117 (create) and V BR-GEN-125. Revision +1 on update, goal reconcile on update and delete: absent. `modules/tasks/public.py:515-522, 639-655, 833-846` |
| G7 | Goal lifecycle, manual progress, delete detaching tasks, milestone toggle | **STILL THERE** | `fn-lifecycle--Goal.md` byte-identical. UC-GOA-02 says only "deletes the Goal"; detaching tasks absent (`modules/tasks/public.py:968-994`). Manual mode absent (`modules/goals/public.py:571-573, 710-714`). Toggle absent (`web/goals/goal-detail.tsx:60-72, 307`). |
| G8 | Change password | **PARTLY (improved)** | Fixed: "deletes the existing Login Sessions and creates a new Login Session" (`core/auth/routes.py:677-688`). Still absent: current-password check, 403 / "The current password is incorrect." (`routes.py:670-671`, `locales/account.json:30`), max 128, success message. The confirmation match exists only as "Password.mismatch" in the catch-all. |
| G9 | Login content | **STILL THERE** | Origin 403 and anonymous CSRF are absent from UC-AUT-04 (`routes.py:311-316`). Also absent: per-minute window (`:154`), counters cleared on success (`:218-220`), omitted identifier = account 1 (`:352-358`), 503 busy (`:375-385`), session lifetime (`:411`). The backoff formula is still a success-path step. |
| G10 | Auth fragmentation | **STILL THERE, worse** | Still three auth capability pages (`cap-9056fbe1`, `cap-e4115d2f`, `cap-fc749882`), plus 47 auth rules in the catch-all. |

## E. New errors since round two (most damaging first)

These are statements that were not wrong in round two, either because they did not exist there or because the page said nothing.

| # | Page and statement | What the code says | Evidence |
|---|---|---|---|
| E1 | **"Current password must be between 12 and 128 characters"**: BR-AUT-06, 07, 08 (rules page), F: auth line 5, UC-AUT-04 BR-AUT-07. | Every current-password field accepts 1-128: login, reauthenticate, change-password current. Only *new* passwords need ≥ 12. A tester following the page would expect an 11-character login to be refused. | `core/auth/schemas.py:62, 99`, `core/auth/google_schemas.py:27` |
| E2 | **"External client" as the actor of web-driven auth use cases.** F: auth rows UC-AUT-01/02/03/04/05/06, UC-AUT-04 Actors, "Who uses it: External client". Also "An **external client** can also end all of a user's sessions except the current one", which reintroduces round one's wording. | Session check, Google start, unlink, login, logout and reauth are all called by the web app. Revoke-others acts only on the caller's own account, with that account's session and CSRF token. | `apps/web/src/core/session.ts:18`, `apps/web/src/app/(public)/login/page.tsx:300, 311`, `web/account/google-link.tsx:113-133`, `apps/web/src/core/app-shell/use-shell-session.ts:117`; `core/auth/routes.py:1237-1248` |
| E3 | **F: tasks** "Tasks can also be created by accepting an **AI-proposed** plan" (U). | Removed in round two, now back. Proposals come in as gadget input; the UI calls them owner-prepared; plan proposals are explicitly not an agent tool. | `locales/taskGoal.json:48`, `apps/web/src/modules/dashboard/gadgets/goals-gadget.tsx:21, 64`, `modules/goals/tools.py:3` |
| E4 | **UC-TAS-04 / UC-TAS-05: per-screen split with a copied body.** Both pages list exactly the same checks and rules (empty patch, revision bound, "Milestone title" 1-500, not found, BR-TAS-27). Neither has the stale-revision or exhausted check, a write step or a postcondition. | The list sends only `{status: done/todo, expected_revision}`, so the title rules cannot fire there. The form sends every field, so the empty-patch rule cannot fire there. Both PATCHes run the revision check, bump the revision and reconcile the goal. | `web/tasks/task-list.tsx:348-349`, `web/tasks/task-form.tsx:203-213`, `modules/tasks/public.py:548-566, 639-655` |
| E5 | **BR-GEN-123** (N14 new form) on 6 pages, now naming "create task" among the operations that compute completion. | Progress %; task creation normally leaves the goal untouched. | `modules/goals/public.py:296-302, 519-528` |
| E6 | **UC-GOA-01 step 4** "checks that a new goal does not link to tasks **that do not exist yet**". | Any task link on a new goal is refused, existing task or not (E2 on the same page says so correctly). | `modules/goals/public.py:548-549` |
| E7 | **UC-TAS-02 hedges ("may", "(conditional): Goal").** These are the only "may" statements in the sampled use cases, and both are this one. | Practically never happens: a new task cannot yet be linked by a milestone, so reconcile writes only if stored progress has drifted. A product owner reads "may" as a real outcome to test. The goal changes that do happen (update, delete) carry no "may" at all. | `modules/tasks/public.py:960-965`, `modules/goals/public.py:519-528` |
| E8 | **UC-TAS-01 "Side effects (conditional): Task".** | Task creation is the main, unconditional effect (only an idempotent replay creates nothing). The side effect that is missing is on the Goal: milestones appended, progress recomputed, revision +1, manifest stored. | `modules/goals/public.py:1053-1065, 1089-1102` |
| E9 | **UC-AUT-04 precondition "Requires get auth redis"**. | A dependency-injection name, not an access check. The real preconditions of `POST /login` are an allowed Origin (403 "Origin is not allowed") and a valid anonymous CSRF token (403 "CSRF token is invalid"), and neither appears in the use case. Classed V. | `core/auth/routes.py:300, 311-316` |
| E10 | **BR-GOA-04/05, BR-GEN-33**: the goal title labelled "Milestone title" (N13 spreading to goals). | The goal-title rule therefore disappears from the goal pages. | `modules/goals/schemas.py:33`, `modules/goals/models.py:92`; milestone title at `modules/goals/schemas.py:21` |
| E11 | **BR-AUT-29** "Authentication is temporarily unavailable when the matching stored value is not found" (classed V). | Raised when the Google OAuth state could not be *stored* (`SET NX` failed), not when a lookup misses. | `core/auth/routes.py:755-764` |
| E12 | **BR-GOA-03 "Inconsistency" flag** (N12 new location). | 0-100 in schema, DB check and form. | `modules/goals/schemas.py:37`, `modules/goals/models.py:47`, `web/goals/goal-form.tsx:221-222` |

Checked and found correct:
- **"Requires …" preconditions on task and goal use cases.** Every write use case says "Requires workspace write" and every read says "Requires workspace observer read". These are exactly the dependencies on the endpoints (`modules/tasks/routes.py:33-36, 122, 159, 180`; `modules/goals/routes.py:32-35, 90, 127, 149, 171`). UC-AUT-09 "Requires account write" is also the real dependency (`core/auth/routes.py:655`). None is wrong. All are unexplained, and all cite `api.ts` (CITE_WRONG).
- **"may" in other sampled statements.** Every other "may" is inside a quoted error message ("A goal may contain at most 100 …") and matches the code.

## F. Structure checks requested

### Rules that sit in the catch-all page (`fn-rules--cap-gen.md`) but belong to one feature

Of the catch-all's 134 rules, **96 clearly belong to one feature**:

| Feature | Rules | Count |
|---|---|---|
| Tasks | 08, 10, 11, 12, 34, 37, 40, 68, 73, 99, 102, 103, 112, 113, 117, 118, 119, 121, 122, 124, 125 | 21 |
| Goals | 18, 32, 33, 35, 49, 71, 97, 120, 123, 134 | 10 |
| Auth | 01, 02, 24, 39, 42-48, 50, 51, 54, 57, 58, 60-64, 67, 69, 72, 74-81, 85-88, 94, 96, 100, 104, 105, 107, 110, 116, 128, 129, 131 | 47 |
| Account deletion | 03, 06, 07, 23, 55, 70, 83, 84, 89, 101, 106, 109, 111, 114, 115, 127 | 16 |
| Preferences | 09, 41 | 2 |

The other 38 are export fences and pages, seed guards, and rules shared by tasks and goals.

Five examples:
1. BR-GEN-99 / 73: "due_date and due_at are mutually exclusive", the core task create/update rule (`modules/tasks/schemas.py:37-38`, `modules/tasks/public.py:613-614`).
2. BR-GEN-113: "completed_at is only valid for a done task" (`modules/tasks/public.py:628-629`). It is on no task page.
3. BR-GEN-102 / 103: task update stale-revision checks, "Task link changed during update" and "Expected revision N but task is at M" (`modules/tasks/public.py:553-560`). They are missing from UC-TAS-04 and UC-TAS-05.
4. BR-GEN-49: goal delete detaches linked tasks and refuses when a task revision is exhausted (`modules/tasks/public.py:990-991`). It is missing from UC-GOA-02.
5. BR-GEN-02 "Password.mismatch" and BR-GEN-94 "Too many authentication attempts": change-password and login rules.

As a consequence, the task rules page has only one create/update payload rule (BR-TAS-31 empty patch, plus the mislabelled BR-TAS-15/16). 16 of its 41 rules are accept-plan rules.

### Use cases split per screen: is each traced to the right UI element?

| Use case | Traced element | Right? | Evidence |
|---|---|---|---|
| UC-TAS-02 Create task | Task form submit | Yes | `web/tasks/task-form.tsx:284-288` (create via `apps/web/src/modules/dashboard/gadgets/tasks-gadget.tsx:70`) |
| UC-TAS-03 Delete task | "Delete task" on Task detail | Yes, but the confirm dialog is skipped | `web/tasks/task-detail.tsx:107-108, 209-259` |
| UC-TAS-04 Mark task state | "Mark {title} {state}" on Task list | Element yes (the checkbox aria-label, `web/tasks/task-list.tsx:182-186`); the text is the raw template; the body is not this element's behaviour (E4) | `locales/taskGoal.json:79` |
| UC-TAS-05 Update task | Task form submit | Yes (reached from "Edit task", `web/tasks/task-detail.tsx:105, 357`); the body is copied (E4) | `web/tasks/task-form.tsx:212-213` |
| UC-TAS-06 View/Search Task | "Review current task" on Task list | **No**: a 409-only button that navigates to the task; viewing is the list and its view select | `web/tasks/task-list.tsx:226-246, 93, 302` |
| UC-GOA-03 Edit goal | "Edit goal" on Goal detail | Yes | `web/goals/goal-detail.tsx:225` |
| UC-GOA-01 Create goal | "Create goal" on "the screen" | Label yes; screen unnamed | `web/goals/goal-form.tsx:320` |
| UC-GOA-05 View/Search Goal | "Action refresh current goal" | **No**: the 409 "Load current goal" button | `web/goals/goal-form.tsx:117-120, 375-387` |
| UC-TAS-01 Accept plan | "Accept plan" on Proposal review | Yes; confirm dialog and receipt skipped | `locales/taskGoal.json:150`, `web/goals/proposal-review.tsx:80-93, 146-195` |
| UC-AUT-09 Change password | "Change password" on the dialog | Yes | `web/account/change-password-dialog.tsx:147-149` |

## G. Usefulness (separate from correctness)

Question: could a product owner (a) understand what the feature does and (b) write acceptance tests from the page, without opening the code?

| Page | (a) understand | (b) write acceptance tests | What blocks it |
|---|---|---|---|
| F: tasks | Partly | No | No task statuses or list views (inbox/today/upcoming/blocked/completed/all, `modules/tasks/public.py:687-711`); no done <-> completed rule; "search" is not in the UI; half of the page is the misplaced "View/Search Task" stub with filter rules and raw text ("task is None"). |
| F: goals | Yes, basic | No | No goal statuses, manual vs automatic progress, delete detaching tasks or conflict UX. Two "View/Search Goal" stubs ("Action refresh current goal", "goal is None", an internal 100-ID lookup) fill the second half. |
| F: auth | Yes | Partly | The false 12-128 current-password rule would produce failing tests. "External client" hides that these are screens. Nothing on session lifetime, backoff or the busy 503. |
| UC-TAS-02 Create task | Yes | Partly | Happy path and 3 real errors are testable. 5 of 8 exceptions cannot be triggered from the form (idempotency, occupied ID, > 2 goals, > 100 IDs, goal revision). Missing: default status (API `inbox` vs form `todo`, `modules/tasks/schemas.py:20` vs `web/tasks/task-form.tsx:248`), done → `completed_at`, 403. Messages are API strings; the user sees "Could not save the task changes." (`locales/taskGoal.json:24`). |
| UC-TAS-05 Update task (form) | Barely | No | No stale-revision step, no effects (status, `completed_at`, revision +1, goal progress), no conflict UX ("Your draft is retained", "Load current task", "Use current revision": `locales/taskGoal.json:16, 84`; `web/tasks/task-form.tsx:117-176`). Step 4 is raw code. Rules are identical to the list page. |
| UC-AUT-09 Change password | Yes | Mostly | Missing: the current-password check (403, "The current password is incorrect."), the confirmation match, the disabled-button rules, max 128, the success message "Password changed. Other sessions were signed out." (`locales/account.json:27-31`, `web/account/change-password-dialog.tsx:49-73`). The page includes a false "Invalid email identifier" exception. |

Blockers common to all pages:
- Actor "User (not determined)".
- API messages quoted instead of UI messages.
- Raw templates and code fragments.
- Each use case's rules scattered between the feature rules page and the catch-all.
- Permission names without meaning.
- Test pages whose expected results are "; no data changed" or "the postconditions hold".

## H. The 10 most important remaining gaps

1. **Task status and completion.** done <-> `completed_at` (DB invariant); the list toggles done/todo; default status `inbox` in the API vs `todo` in the form; `completed_at` allowed only for done; title and status cannot be cleared. Lifecycle page still empty. `modules/tasks/schemas.py:20, 72-75`, `modules/tasks/public.py:438, 515-522, 628-629`, `modules/tasks/models.py:48`, `web/tasks/task-list.tsx:349`, `web/tasks/task-form.tsx:248`
2. **Update and delete effects and conflict handling.**
   - Missing from UC-TAS-04/05: the stale and exhausted checks, revision +1, goal reconcile.
   - Missing from UC-TAS-03: goal reconcile on delete.
   - Missing everywhere: 409 with `current_revision`, and the UI recovery (draft kept, "Load current task", "Review current task", delete retry).
   - `modules/tasks/public.py:548-566, 639-655, 833-846`, `modules/tasks/routes.py:48-55`, `web/tasks/task-form.tsx:117-176`, `web/tasks/task-list.tsx:357-366`, `web/tasks/task-detail.tsx:158-200`
3. **Permission meaning.**
   - Owner role required, else 403 "Workspace owner required".
   - Instance admin is a read-only viewer: 403 on writes, UI controls disabled.
   - Module gate.
   - `core/workspaces/dependencies.py:158-168, 228-245`, `modules/tasks/routes.py:29-30`, `web/tasks/task-list.tsx:184`, `web/tasks/task-detail.tsx:357, 405`
4. **Goal statuses, lifecycle, manual progress.** Statuses active/completed/paused/cancelled; the progress input appears only in manual mode; `manual_progress` cannot be cleared. `modules/goals/schemas.py:12, 38-39, 88-89`, `modules/goals/public.py:571-573, 710-714`, `web/goals/goal-form.tsx:198-228`
5. **Goal delete effects.** The goal is hard-deleted; linked tasks are detached with revision +1; deletion is refused when a linked task's revision is exhausted. UC-GOA-02 is silent. `modules/goals/public.py:824-829`, `modules/tasks/public.py:968-994`
6. **Change password.** Current password verified (403, "The current password is incorrect."), confirmation match, max 128, success message. `core/auth/routes.py:670-671`, `locales/account.json:27-31`, `web/account/change-password-dialog.tsx:49-73`
7. **Login.**
   - Origin and anonymous CSRF checked before any counter moves.
   - 5 attempts per IP per minute.
   - Backoff 2^(n-3) s, capped at 900 s, on failure only; counters cleared on success.
   - Omitted identifier signs in account 1.
   - 503 "Sign-in is temporarily busy".
   - Session lifetime.
   - `core/auth/routes.py:154-173, 216-227, 311-330, 352-358, 375-385, 411`
8. **Accept plan outcome.** Idempotent replay (`already_accepted`) checked first; milestones appended, revision +1 and manifest stored on the goal; confirm dialog and receipt. `modules/goals/public.py:1053-1065, 1089-1102`, `web/goals/proposal-review.tsx:80-93, 146-195`
9. **Rule placement.**
   - 96 of 134 catch-all rules belong to one feature.
   - Task create/update payload rules (due XOR, offset, entities, description, `completed_at`, 2-goal cap, update stale messages) live only there and are not linked from the update use cases.
   - Section F.
10. **UI vocabulary.**
    - Pages quote API errors; the UI shows other strings ("Could not save the task changes.", the proposal conflict text, "Linked goal progress will be refreshed").
    - Task list views (inbox/today/upcoming/blocked/completed/all, default timezone Asia/Ho_Chi_Minh) are absent.
    - `locales/taskGoal.json:16, 24, 52, 113`, `modules/tasks/public.py:687-711`, `web/tasks/task-list.tsx:93, 302`

---

## A. Detail: task pages

### A1. F: Owner task management (`fn-feature--cap-81273fd8.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Owners fetch, open, update, delete tasks from the task screens | C | `modules/tasks/routes.py:63-195` | NEAR |
| 5 | "Owners can view **and search** their tasks" | W | The UI never sends `q` (`web/tasks/task-list.tsx:302`) | NEAR |
| 5 | Results in pages of 1-100 | C | `modules/tasks/routes.py:79` | WRONG (api.ts) |
| 5 | Cursor ≤ 512; time filters need an offset | C x2 | `modules/tasks/schemas.py:160, 162-168` | OK x2 |
| 5 | Change a task's state directly from the list | C | `web/tasks/task-list.tsx:348-349` | NONE |
| 5 | Edit details in the task form with validation and revision check | C | `web/tasks/task-form.tsx:212-213` (G2 improved) | NEAR |
| 5 | Revision 1…2^53-1; revision checks guard edits | C | `modules/tasks/routes.py:183`, `modules/tasks/public.py:548-566` | WRONG |
| 5 | Delete hides from live views, keeps history | C | `modules/tasks/public.py:829-832` | WRONG |
| 5 | "accepting an **AI-proposed** plan" | **U** | E3 | NEAR |
| 5 | Idempotency scope must be valid | V | server-composed invariant (`modules/tasks/public.py:410-413`) | OK |
| 9 | Who uses: "User" | V | | NONE |
| 15-20 | 6 use-case rows | C x6 | | OK x6 |
| 29-30 | UC-TAS-06 Goal "not stated", Actors | V x2 | | WRONG x2 |
| 31, 40 | Trigger and step 1 "Review current task" | W x2 | 409-only navigation button (`web/tasks/task-list.tsx:226-246`) | WRONG x2 |
| 36 | Requires workspace observer read | C | `modules/tasks/routes.py:33-35` | WRONG |
| 41, 43 | Offset rule; IANA timezone | C x2 | `modules/tasks/schemas.py:166-167`, `modules/tasks/public.py:746-747` | OK x2 |
| 42, 44 | "validates the request"; "task is None" | V x2 | | OK x2 |
| 48 | Shows "instant filters must include a timezone offset" | W | The route returns "Invalid task filters" (`modules/tasks/routes.py:99-107`) | OK |
| 49 | Shows IANA message | C | | OK |
| 50 | "rejected (task missing)" | V | | OK |
| 54-64 | BR-TAS-01, 02, 08, 12, 14, 32, 38 | C x7 | | OK x7 |
| 56, 58, 59 | BR-TAS-03, 09, 10 duplicates | V x3 | | OK x3 |
| 63 | BR-TAS-37 shown message | W | as line 48 | OK |
| 68 | Screen Task list | C | | OK |
| 80-82, 86 | Screens table x3, Data Task | C x4 | | NONE x2, OK x2 |
| **Totals** | **46** | **C 30, W 5, U 1, V 10** | | **OK 30, NEAR 4, WRONG 8, NONE 4** |

### A2. R: Owner task management (`fn-rules--cap-81273fd8.md`, 41 rules, no flags)

| Rule | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-TAS-01, 02, 04, 08, 12, 14, 17, 18, 19, 21, 22, 24, 25, 29, 30, 31, 32, 33, 34, 35, 36, 38, 39 | C x23 | Cited lines verified. 14 of them are accept-plan rules. | OK x23 |
| BR-TAS-03, 05, 06, 09, 10, 16 | V x6 | Duplicates; BR-TAS-05 cites `modules/goals/schemas.py:76` | OK x5, NEAR x1 |
| BR-TAS-07, 11, 28 | V x3 | Idempotency scope: server-composed invariant | OK x3 |
| BR-TAS-13 "Task index has a value limit" | V | 0-99 not given (`modules/goals/schemas.py:163`) | OK |
| BR-TAS-23, 26 | V x2 | Internal bounds (`modules/goals/public.py:497`, `modules/tasks/public.py:869`) | OK x2 |
| BR-TAS-40 "any state → datetime.now(UTC)"; BR-TAS-41 "a calculation is applied" | V x2 | Status is kept; only `deleted_at` is set and revision +1 | OK x2 |
| BR-TAS-15 "Milestone title 1-500" | W | Task title (`modules/tasks/schemas.py:49`) | OK |
| BR-TAS-20 "no goal identifier is given" | W | N11 (`modules/tasks/public.py:788-802`) | OK |
| BR-TAS-27 "no locator … session lookup" | W | N11 (`modules/tasks/public.py:530-544`) | OK |
| BR-TAS-37 shown message | W | "Invalid task filters" (`modules/tasks/routes.py:99-107`) | OK |
| **Totals** | **41: C 23, W 4, U 0, V 14** | | **OK 40, NEAR 1** |

### A3. UC-TAS-02 Create task (`fn-uc--UC-TAS-02.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8, 9 | Goal "The system creates Task."; Actors | V x2 | | WRONG x2 |
| 10, 20 | Trigger and step 1: submits Task form | C x2 | `web/tasks/task-form.tsx:284-288` | WRONG x2 |
| 11 | "Side effects (conditional): Goal" | W | E7 | WRONG |
| 16 | Requires workspace write | C | `modules/tasks/routes.py:122` | WRONG |
| 21 | Due XOR | C | | OK |
| 22 | Title, description, offset, ≤ 100 unique entities | C | title at `:18`, entities at `:39-40` not cited | NEAR |
| 23, 24 | "For a task created from an accepted plan …" idempotency, occupied ID | V x2 | Qualified, but not part of this use case | OK x2 |
| 25 | Creates the record | C | | OK |
| 26 | Recalculates goal progress | C | Only when `goal_id` is set (`modules/tasks/public.py:465-474`) | OK |
| 27 | "**may** update the Goal record" | W | E7 | OK |
| 31-33 | E1 XOR; E2 entities; E3 inactive goal | C x3 | `modules/tasks/public.py:330-337, 364-365` | OK x3 |
| 34, 35 | E4/E5 accepted-plan idempotency, occupied ID | V x2 | qualified, misplaced | OK x2 |
| 36-38 | E6 > 2 goals; E7 > 100 linked IDs; E8 goal revision exhausted | W x3 | Unreachable on create (one goal; see line 27) | OK x3 |
| 42 | Post: record created | C | | OK |
| 43 | Post: "may update the Goal" | W | | OK |
| 47-49, 54, 56 | BR-GEN-08, 10, 12, 59, 99 | C x5 | | OK x5 |
| 50 | BR-GEN-120 "No calculation details …" | V | | OK |
| 51 | BR-GEN-123 | W | E5 | OK |
| 52 | BR-GEN-34 "Milestone title" | W | Task title (`modules/tasks/schemas.py:18`) | OK |
| 53, 58, 63 | BR-GEN-37, BR-TAS-11, 28 duplicates | V x3 | | OK x3 |
| 55, 57, 59, 61, 62 | BR-GEN-71, BR-TAS-07, 17, 19, 23 | W x5 | Unqualified; cannot run on this path | OK x5 |
| 60 | BR-TAS-18 active goal | C | | OK |
| 67 | Screen Task form | C | | WRONG |
| **Totals** | **41** | **C 18, W 13, U 0, V 10** | | **OK 33, NEAR 1, WRONG 7** |

### A4. UC-TAS-03 Delete task (`fn-uc--UC-TAS-03.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal: hidden from live views, history kept | C | `modules/tasks/public.py:829-831` | WRONG |
| 9 | Actors | V | | WRONG |
| 10, 19 | Trigger and step 1 "Delete task" on Task detail | C x2 | `web/tasks/task-detail.tsx:107-108`; confirm dialog skipped | WRONG x2 |
| 15 | Requires workspace write | C | `modules/tasks/routes.py:180` | WRONG |
| 20 | "checks task is still live … when no goal is given" | W | N11 | OK |
| 21, 22 | Found; revision matches | C x2 | | OK x2 |
| 23-25 | Updates record; `deleted_at` = now UTC; revision +1 | C x3 | `modules/tasks/public.py:831-832` | OK x3 |
| 29 | E1 "when no goal is given and no live task matches" | W | N11 | OK |
| 30, 32 | E2 not loaded; E4 revision exhausted | C x2 | | OK x2 |
| 31 | E3 "If the condition is not met … (task conflict)" | V | | OK |
| 36, 37 | Post x2 | C x2 | | OK x2 |
| 41, 44-46 | BR-TAS-04, 32, 34, 35 | C x4 | | OK x4 |
| 42 | BR-TAS-05 duplicate | V | | NEAR |
| 43 | BR-TAS-20 | W | | OK |
| 47, 48 | BR-TAS-40, 41 | V x2 | | OK x2 |
| 52 | Screen Task detail | C | | WRONG |
| **Totals** | **26** | **C 18, W 3, U 0, V 5** | | **OK 19, NEAR 1, WRONG 6** |

Not on the page: goal reconcile (`modules/tasks/public.py:833-846`), the confirm dialog bound to id + revision (`web/tasks/task-detail.tsx:209-259`), "Linked goal progress will be refreshed" (`locales/taskGoal.json:113`), 404/409 codes.

### A5. UC-TAS-04 Mark task state (`fn-uc--UC-TAS-04.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal: change a task's state from the list | C | done/todo only (`web/tasks/task-list.tsx:349`), not said | WRONG |
| 9 | Actors | V | | NEAR |
| 10, 19 | Trigger and step 1 "Mark {title} {state}" | V x2 | raw template (`locales/taskGoal.json:79`) | WRONG x2 |
| 15 | Requires workspace write | C | | WRONG |
| 20-22 | Empty patch; revision bound and title; task exists | C x3 | Server checks run on this PATCH; the title cannot be sent from the list (usefulness) | OK x3 |
| 26, 27 | E1 empty patch; E2 missing | C x2 | | OK x2 |
| 31, 35 | BR-TAS-06, 31 | C x2 | | OK x2 |
| 32 | BR-TAS-15 "Milestone title" | W | task title | OK |
| 33 | BR-TAS-16 duplicate | V | | OK |
| 34 | BR-TAS-27 | W | N11 | OK |
| 39 | Screen Task list | C | | OK |
| **Totals** | **16** | **C 10, W 2, U 0, V 4** | | **OK 11, NEAR 1, WRONG 4** |

### A6. UC-TAS-05 Update task (`fn-uc--UC-TAS-05.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal: change details from the Task form with validation and revision checks | C | `web/tasks/task-form.tsx:212-213` | WRONG |
| 9 | Actors | V | | NEAR |
| 10, 19 | Trigger and step 1 submits Task form | C x2 | | WRONG x2 |
| 15 | Requires workspace write | C | | WRONG |
| 20, 21 | Empty patch; revision bound and title | C x2 | | OK x2 |
| 22 | "locator is None and not await session.scalar(...)" | V | raw code | OK |
| 26 | E1 empty patch | C | | OK |
| 27 | E2 "rejected (task missing)" | V | | OK |
| 31, 35 | BR-TAS-06, 31 | C x2 | | OK x2 |
| 32, 34 | BR-TAS-15, 27 | W x2 | | OK x2 |
| 33 | BR-TAS-16 | V | | OK |
| 39 | Screen Task form | C | | WRONG |
| **Totals** | **16** | **C 10, W 2, U 0, V 4** | | **OK 10, NEAR 1, WRONG 5** |

No postcondition and no write step on either page. Missing: stale and exhausted (`modules/tasks/public.py:548-566`), due XOR on the merged values (`:613-614`), active goal on a re-link (`:615-620`), `completed_at` only for done (`:628-629`), done <-> `completed_at` (`:515-522`), revision +1 (`:639`), goal reconcile (`:641-655`).

### A7. Test scenarios: Owner task management (`fn-tests--cap-81273fd8.md`, 37 rows x 2 = 74)

| Rows | Class | Evidence / note | Cite |
|---|---|---|---|
| 6 main-flow cells "the postconditions hold"; 7 cells "; no data changed" with no message | V x13 | 03-01…04, 04-01, 04-03, 05-01, 05-03, 01-01, 01-03, 01-05 (manifest invariant), 02-01, 06-01 | NEAR x13 |
| Cells with a correct message: 03-05, 04-02, 05-02, 01-02, 01-04, 01-06…01-14, 02-02, 02-03, 02-04 | C x17 | | NEAR x17 |
| 01-15 "due_date and due_at are mutually exclusive" | W | The proposal validator fires first (`modules/goals/schemas.py:194-195`) | NEAR |
| 01-16 "goal_id must identify an active goal" | W | Unreachable (`modules/goals/public.py:1016-1019`) | NEAR |
| 02-05…02-09 | W x5 | Accept-plan-only or unreachable on create | NEAR x5 |
| Coverage "—" although tests exist: 02-01, 02-02, 04-02, 05-02, 01-02, 01-15, 06-01 | W x7 | `tests/unit/modules/tasks/test_schemas.py:28, 57, 96`, `tests/unit/modules/goals/test_schemas.py:136, 149`, `tests/unit/modules/tasks/test_scope.py:65` | NONE x7 |
| Other 30 coverage cells "—" | C x30 | No service-level delete, update or accept-plan tests exist | NONE x30 |
| **Totals** | **74: C 47, W 14, U 0, V 13** | | **NEAR 37, NONE 37** |

Still no scenario for status/completion, list views, permissions, the 409 recovery UI, or stale revision on update.

## B. Detail: goal pages

### B1. F: Goal and task management (`fn-feature--cap-3f0d8680.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | "manage goals and tasks in one place" | V | | NEAR |
| 5 | Fetch/create/update/delete goals; create tasks from a task form | C x2 | `web/goals/api.ts`, `web/tasks/task-form.tsx:214` | NEAR x2 |
| 5 | Milestones, entity refs, calculated progress | C | | NEAR |
| 5 | ≤ 100 milestones (N3 fixed); progress 0-100 | C x2 | `modules/goals/models.py:58`, `modules/goals/schemas.py:37` | OK x2 |
| 5 | Milestone title 1-500 | C | `modules/goals/schemas.py:21`; cites the goal title `:33` | NEAR |
| 5 | Update or delete tasks on the task screens | C | | WRONG |
| 5 | Delete goal permanently from detail, only if found and current | C | `modules/goals/public.py:806-829` | WRONG |
| 5 | Update saved only when valid and revision current | C | | WRONG |
| 5 | Title not clearable; empty update rejected; new goal cannot link tasks | C x3 | | OK x3 |
| 9 | Who uses: User | V | | NONE |
| 15-17, 19 | UC rows GOA-02, 03, 01, 04 | C x4 | | OK x4 |
| 18 | UC-GOA-05 "View/Search Goal" | V | It is the 409 "Load current goal" | OK |
| 28-30, 39, 40, 42 | UC-GOA-05 Goal, Actors, Trigger, step 1, "goal is None", lookup ≤ 100 | V x6 | | NEAR x2, OK x4 |
| 35, 79 | Requires workspace observer read (x2) | C x2 | `modules/goals/routes.py:32-34` | WRONG x2 |
| 41, 84 | Progress formula (x2) | C x2 | | OK x2 |
| 46, 53 | Goal missing; BR-GOA-09 | C x2 | | OK x2 |
| 47, 89 | Shows "Linked task lookup requires at most 100 unique IDs" | W x2 | Unreachable; the UI shows `goal.readFailed` (`web/goals/goal-form.tsx:383`) | OK x2 |
| 51, 93 | BR-GEN-123 | W x2 | E5 | OK x2 |
| 52, 94, 85 | BR-GEN-71 x2, lookup step | V x3 | invariant | OK x3 |
| 57 | Screen "Action refresh current goal" | V | | OK |
| 72-73 | UC-GOA-04 Goal, Actors | V x2 | | NEAR x2 |
| 74, 83 | UC-GOA-04 Trigger, step 1 | C x2 | | WRONG x2 |
| 98 | Screen Goal list | C | | WRONG |
| 110-113 | Screens table (3 C, 1 V) | C x3, V | | NONE x4 |
| 117-118 | Data Goal, Task | C x2 | | OK x2 |
| **Totals** | **50** | **C 30, W 4, U 0, V 16** | | **OK 28, NEAR 9, WRONG 8, NONE 5** |

### B2. R: Goal and task management (`fn-rules--cap-3f0d8680.md`, 20 rules + 1 flag)

| Rule | Class | Evidence / note | Cite |
|---|---|---|---|
| BR-GOA-01, 02, 03, 06, 07, 08, 09, 10, 11, 12, 13, 14, 17, 18, 19, 20 | C x16 | Verified. BR-GOA-10 cites the delete check and BR-GOA-17 the update check. | OK x16 |
| BR-GOA-04 "Milestone title 1-500" | C | True for milestones (`modules/goals/schemas.py:21`); the citation and traceability are the goal title (E10) | NEAR |
| BR-GOA-05 | V | duplicate | NEAR |
| BR-GOA-15 "> 100 or contain duplicates" | W | N10 (`modules/goals/public.py:612-614`) | OK |
| BR-GOA-16 historical links | V | invariant | OK |
| Flag on BR-GOA-03 | W | E12 | NONE |
| **Totals** | **21: C 17, W 2, U 0, V 2** | | **OK 18, NEAR 2, NONE 1** |

### B3. UC-GOA-01 Create goal (`fn-uc--UC-GOA-01.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal | C | | WRONG |
| 9 | Actors | V | | NEAR |
| 10 | Trigger "Create goal" on "the screen" | C | `web/goals/goal-form.tsx:320` | WRONG |
| 15 | Requires workspace write | C | | WRONG |
| 19 | Step 1 | C | | NEAR |
| 20, 22-25 | Unique IDs; 100 refs; creates; progress formula; (step 3 below) | C x4 | Progress only when not manual (`modules/goals/public.py:571-573`) | OK x4 |
| 21 | Step 3: ≤ 100 milestones, progress range, title 1-500 | C | N3 fixed; title `:33` not cited | NEAR |
| 22 | Step 4 "tasks that do not exist yet" | W | E6 | OK |
| 29-32 | E1-E4 | C x4 | | OK x4 |
| 36 | Post | C | | OK |
| 40 | BR-GEN-123 | W | | OK |
| 41-43, 46-48 | BR-GEN-59, BR-GOA-02, 03, 07, 13, 14 | C x6 | | OK x6 |
| 44 | BR-GOA-04 | C | | NEAR |
| 45 | BR-GOA-05 | V | | NEAR |
| **Totals** | **25: C 21, W 2, U 0, V 2** | | | **OK 17, NEAR 5, WRONG 3** |

Not shown: description/outcome ≤ 10000, duplicate `entity_ids`, default status active, manual progress, 403, "Could not save the goal changes." (`locales/taskGoal.json:41`).

### B4. UC-GOA-03 Edit goal (`fn-uc--UC-GOA-03.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal | C | | WRONG |
| 9 | Actors | V | | NEAR |
| 10, 19 | Trigger and step 1 "Edit goal" on Goal detail | C x2 | `web/goals/goal-detail.tsx:225` | WRONG x2 |
| 15 | Requires workspace write | C | | WRONG |
| 20-25 | No-op; revision ≥ 1; stale; exhausted; progress; save | C x6 | Step 6 only when not manual (`modules/goals/public.py:710-714`) | OK x6 |
| 29-34, 37, 39, 40 | E1-E6, E9, E11, E12 | C x9 | | OK x9 |
| 35 | E7 "any task is linked more than once" | W | N10 | OK |
| 36, 38 | E8 historical; E10 lookup ≤ 100 | V x2 | invariants | OK x2 |
| 44 | Post | C | | OK |
| 48, 51, 58 | BR-GEN-120, 71, BR-GOA-16 | V x3 | | OK x3 |
| 49 | BR-GEN-123 | W | | OK |
| 50, 52-56, 59-62 | BR-GEN-59, 97, BR-GOA-06, 08, 11, 12, 17, 18, 19, BR-TAS-05 | C x10 | | OK x10 |
| 57 | BR-GOA-15 | W | | OK |
| 66 | Screen Goal detail | C | | WRONG |
| **Totals** | **40: C 31, W 3, U 0, V 6** | | | **OK 34, NEAR 1, WRONG 5** |

Not shown: the 409 UX ("Your draft is retained", "Load current goal": `locales/taskGoal.json:34`, `web/goals/goal-form.tsx:95-131`), `manual_progress`, duplicate `entity_ids`, revision +1 (`modules/goals/public.py:715`), linked milestones take their task's completion (`:631-633`).

### B5. UC-TAS-01 Accept plan proposal into tasks (`fn-uc--UC-TAS-01.md`)

| Line | Statement | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8, 9, 14 | Goal "The system creates Task."; Actors; "+2 more" note | V x3 | | NEAR x3 |
| 10, 22 | Trigger and step 1 "Accept plan" on Proposal review | C x2 | `locales/taskGoal.json:150`; confirm dialog skipped | WRONG x2 |
| 11 | "Side effects (conditional): Task" | V | E8 | WRONG |
| 18 | Requires workspace write | C | `modules/goals/routes.py:171` | WRONG |
| 23, 25-29 | Offset; goal exists; ≤ 100 entities; task fields; tasks created; progress | C x6 | | OK x6 |
| 24 | "task index within its value limit" | V | 0-99 not given | OK |
| 33-35, 37-45 | Offset; missing; different content; inactive; stale; exhausted; 1000; 100 refs; task_index; milestone ID; 100 entities; canonical | C x12 | | OK x12 |
| 36 | Manifest > 100 | V | invariant | OK |
| 46 | "due_date and due_at are mutually exclusive" | W | N15c | OK |
| 47 | Active-goal message | V | unreachable | OK |
| 51 | Post: creates tasks | C | incomplete (E8) | OK |
| rules list | BR-GEN-08, 10, 12, 59, 97; BR-TAS-17, 19, 21, 22, 24, 25, 29, 30, 33, 36, 39 | C x16 | | OK x16 |
| 58 | BR-GEN-123 | W | | OK |
| 59 | BR-GEN-34 milestone title | C | `ProposalMilestone.title` (`modules/goals/schemas.py:160`) | NEAR |
| rules list | BR-GEN-99 message | W | N15c | OK |
| rules list | BR-GEN-37, BR-TAS-07, 11, 13, 18, 26, 28 | V x7 | duplicates, invariants, no value | OK x7 |
| 84 | Screen | C | | WRONG |
| 92 | Open question "+2 more" | V | | NEAR |
| **Totals** | **58: C 40, W 3, U 0, V 15** | | | **OK 48, NEAR 5, WRONG 5** |

Not shown: the replay `already_accepted` checked first (`modules/goals/public.py:1053-1065`), the goal effects (`:1089-1102`), the confirm dialog and receipt (`web/goals/proposal-review.tsx:80-93, 146-195`), `proposal.conflict` UI text (`locales/taskGoal.json:52`).

## C2. Detail: auth pages

### C2.1 F: Account authentication and session management (`fn-feature--cap-fc749882.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 5 | Password or Google sign-in; reauth before sensitive actions | C | `core/auth/routes.py:294, 425-430` | WRONG |
| 5 | Password sign-in gives a session protected by CSRF and attempt limits | C | `routes.py:311-330` | NEAR |
| 5 | Identifier ≤ 320 | C | | OK |
| 5 | Google start: configured, origin, CSRF, rate limit | C | for login/invitation (`routes.py:716-723`) | NEAR |
| 5 | Invitation token 40-256 | C | | OK |
| 5 | Unlink only while another sign-in method remains | C | omits recent reauth (`routes.py:1142`) | NEAR |
| 5 | Reauth with current password | C | | OK |
| 5 | "The current password must be between **12** and 128" | **W** | E1 (`core/auth/google_schemas.py:27`) | WRONG |
| 5 | View sessions, end one, sign out, revoke others | C | `routes.py:1186-1277` | WRONG |
| 5 | Revoke a specific other session | C | | OK |
| 5 | "An **external client** can also end all of a user's sessions except the current one" | **W** | E2 (`routes.py:1237-1248`) | OK |
| 5 | Logout ends the session | C | | OK |
| 5 | Client confirms its session and receives a CSRF token | C | `routes.py:1153-1183` | OK |
| 5 | Replace password ≥ 12; attempt and CSRF protection | C | | NEAR |
| 5 | Change password and unlink in the account UI | C | | NEAR |
| 9, 10 | Who uses: External client; User | V x2 | | NONE x2 |
| 16, 22, 24 | Rows AUT-08, AUT-07 (External client; no web caller), AUT-09 | C x3 | | OK x3 |
| 17-21, 22 | Rows AUT-01, 02, 03, 04, 05, 06 with "External client" | **W x6** | E2 | OK x6 |
| 30 | Screen Change password dialog | C | | OK |
| 34-35 | Data Login Session, User Account | C x2 | | OK x2 |
| 36 | Data "identity" | V | | NONE |
| **Totals** | **30** | **C 19, W 8, U 0, V 3** | | **OK 19, NEAR 5, WRONG 3, NONE 3** |

### C2.2 R: Account authentication and session management (`fn-rules--cap-fc749882.md`, 31 rules + 1 flag)

| Rule | Class | Evidence / note |
|---|---|---|
| BR-AUT-01, 02, 04, 10, 11, 12, 13, 14, 15, 18, 20, 21, 22, 23, 24, 25, 27, 28, 30 | C x19 | Cited lines verified |
| BR-AUT-03, 08 | V x2 | duplicates |
| BR-AUT-05 "Next must be at least 12" | V | variable name for "new password" |
| BR-AUT-05 flag "Inconsistency" | W | The back end also requires ≥ 12 (`core/auth/schemas.py:100`); same false flag as round two's BR-AUT-06 |
| BR-AUT-06, 07 "Current password 12-128" | W x2 | E1 (`core/auth/google_schemas.py:27`, `core/auth/schemas.py:62`); cite WRONG x2 |
| BR-AUT-09 "Purpose must match the required format" | V | `login\|link\|invitation` not given |
| BR-AUT-16, 17 | V x2 | Internal retry and invariant (`routes.py:565-566, 1174-1175`) |
| BR-AUT-19 "remaining count > 0" | W | TTL seconds (`routes.py:195-205`) |
| BR-AUT-26 "Rejected with '_PASSWORD_INCORRECT'" | V | No longer called sign-in; raw constant; the user sees "Password is incorrect" (`routes.py:68, 642-645`) |
| BR-AUT-29 | V | E11 |
| BR-AUT-31 "No calculation details are specified for login" | W | `min(2 ** (failures - 3), 900)` on the cited line (`routes.py:226`) |
| **Totals** | **32: C 19, W 5, U 0, V 8**. Cite: **OK 29, WRONG 2, NONE 1** |

### C2.3 UC-AUT-04 Sign in user with email and password (`fn-uc--UC-AUT-04.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal | C | | NEAR |
| 9 | Actors "External client" | W | E2 (`apps/web/src/app/(public)/login/page.tsx:311`) | WRONG |
| 10 | Trigger POST /login | C | | OK |
| 15 | "Requires get auth redis" | V | E9 | NEAR |
| 19 | Step 1 | C | | NEAR |
| 20 | Step 2: identifier ≤ 320, password ≥ 1 | C | N2 fixed here | OK |
| 21 | Step 3 duplicate of step 2 | V | | OK |
| 22, 23 | CSRF cookie and token present; expiry window | C x2 | `core/auth/dependencies.py:63-74` | OK x2 |
| 24 | Step 6 "per address, globally, and per action" | W | N6 | OK |
| 25, 26 | Read account; create session | C x2 | | OK x2 |
| 27 | Step 9 backoff delay as a main-flow step | W | failure path only (`routes.py:218-227, 330`) | OK |
| 31-33, 35, 36 | E1 CSRF not configured; E2 rate; E3 lock; E5, E6 incorrect | C x5 | | OK x5 |
| 34 | E4 "Invalid email identifier" | W | 401 "Email or password is incorrect" (`routes.py:360-364`) | OK |
| 37 | E7 "Password must contain 12 to 128 characters" | W | not on login | WRONG |
| 41 | Post | C | | OK |
| 45, 47, 49, 51, 53, 55, 56, 58-61 | BR-AUT-01, 12, 25, BR-GEN-01, 129, 45, 60, 74, 79, 86, 94 | C x11 | | OK x11 |
| 46 | BR-AUT-07 "Current password 12-128" | W | E1 | WRONG |
| 48 | BR-AUT-19 | W | | OK |
| 50 | BR-AUT-31 | W | | OK |
| 52, 54 | BR-GEN-128, 131 | V x2 | | OK x2 |
| 57 | BR-GEN-69 "Invalid email identifier" | W | as E4 | OK |
| **Totals** | **38: C 25, W 9, U 0, V 4** | | | **OK 32, NEAR 3, WRONG 3** |

### C2.4 UC-AUT-09 Change account password (`fn-uc--UC-AUT-09.md`)

| Line | Statement (short) | Class | Evidence / note | Cite |
|---|---|---|---|---|
| 8 | Goal | C | omits the current-password check | NEAR |
| 9 | Actors | V | | NEAR |
| 10, 19 | Trigger and step 1 | C x2 | `web/account/change-password-dialog.tsx:147-149` | NEAR x2 |
| 15 | "Requires account write, get auth redis" | C | The real dependency (`core/auth/routes.py:655`) | WRONG |
| 20-24 | New ≥ 12; attempts; read account; CSRF; must differ | C x5 | | OK x5 |
| 25 | All sessions deleted and a new one issued | C | G8 improved (`routes.py:677-688`) | OK |
| 29, 30, 32-34 | E1 429; E2 401; E4 CSRF; E5 not configured; E6 same password | C x5 | | OK x5 |
| 31 | E3 "Invalid email identifier" | W | No email input (`core/auth/public.py:83-88`) | OK |
| 38 | Post | C | | OK |
| 42, 44, 46-49, 51-54 | BR-AUT-04, 30, BR-GEN-45, 51, 54, 60, 74, 79, 86, 94 | C x10 | | OK x10 |
| 43 | BR-AUT-05 "Next …" | V | | OK |
| 45 | BR-GEN-01 email rule | V | no email here | OK |
| 50 | BR-GEN-69 | W | | OK |
| 58 | Screen | C | | OK |
| **Totals** | **32: C 27, W 2, U 0, V 3** | | | **OK 27, NEAR 4, WRONG 1** |

## A8. Lifecycles

Both files are byte-identical to round two, and the classes are unchanged.
- **Lifecycle: Task:** purpose V (cite NEAR); state list C (NONE); empty diagram W (NONE). Evidence: `modules/tasks/schemas.py:20, 51`, `web/tasks/task-list.tsx:349`, `modules/tasks/public.py:515-522`, `modules/tasks/models.py:48`.
- **Lifecycle: Goal:** purpose V (OK); empty States section W (NONE). Evidence: `modules/goals/schemas.py:12, 73`, `modules/goals/models.py:43`. Diagram `[*] --> active` C (NONE).

Not counted: `fn-lifecycle--Task-status.md` (`[*] --> inbox`) and `fn-lifecycle--Task-deleted_at.md` (state "datetime.now(UTC)"; "The available records describe no other Task state changes", W as in round two).
