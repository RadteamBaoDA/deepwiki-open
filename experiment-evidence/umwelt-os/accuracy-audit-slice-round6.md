# Accuracy audit, round 6: Umwelt-OS slice wiki (functional pages)

## Scope

- **Source checked:** `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c` (HEAD verified). Three scripts are modified in the working tree; none is read here. Every `file:line` is repository-relative at that commit. Web paths are shortened: `web/` = `apps/web/src/modules/`, `locales/` = `apps/web/locales/en-us/`.
- **Pages:** the `fn-*.md` files in `slice13-functional_pages/`. Round five: `accuracy-audit-slice-round5.md` (`slice8`).
- **Method:** the same as round five.
  - Every factual statement is counted, except headings, Confidence lines, Id lines, Traceability tables, "Test Scenarios" link lines and "see rules page" link lines.
  - Classes: **C** correct, **W** wrong, **U** unsupported, **V** vague. Citations: **OK**, **NEAR**, **WRONG**, **NONE**.
  - A negative claim is W when the code has the thing. A test row is two statements (scenario/expected, coverage).
  - Internal guards a user can never trigger are V. A check listed as an exception that can never fire is W. A main-flow check step that runs but can never fail is V.
  - Duplicates, "(only when …)" checks, raw-code conditions and "could not be worded" are V.
  - `api.ts` citations: NEAR on Goal/Actor lines, WRONG on triggers, UI steps, side effects and rules.
- **New elements in round six, each classed and reported as its own group:**
  - **Exception table:** When + Result is one statement. A filled "Shown to the user" cell is a second statement. A client that tests only the status and shows one text for every rejection with that status counts as C.
  - **Sequence-diagram arrows:** one statement each (messages, notes, `opt` and `break` labels). An arrow is V as a duplicate only if its text is identical to a flow step. None was. The V arrows here are V because they are vague on their own ("checks task", "validates").
  - **Feature-map edges, ER attributes and relations, overview context-map edges:** one statement each. A wrong CRUD letter on an edge is W.
  - **Mock screen rows:** one statement per element, and one per rule shown for it. A wrong control type is W. A control type that cannot be known from source is V. A button label that is not the real one is V. A rule written as raw code is V.
  - **Sniffer guards:** classed like any rule.
  - **Actor lines:** C only if the endpoint's guard supports them.
  - **Business Rules on UC pages are now ID-only lists.** Each listed ID is one statement, classed by the rule's content and whether it applies to that use case. These lists carry no citation of their own; they are counted as "link only", not in the citation columns.
- **Citations.** Citation classes come from the cited location (route, schema, service line, `api.ts`, locale line 1) plus the NEAR/WRONG cases noted during reading. Not every cited line range was re-opened. Diagram-level elements (arrows, map edges, mocks, ER) share one citation line per diagram; they are not classed per statement.
- New-element statements on sampled pages count in the main total. The overview context map is reported only as a group.

### Sample, and how it maps to round five

All page keys are unchanged, so the main sample maps **by key**. Titles changed on several pages.

| Round-five page | Round-six page (file) | Note |
|---|---|---|
| F: Owner task and goal management | same key `fn-feature--cap-81273fd8.md` | title unchanged; now holds UC-TAS-06, mocks Task list and Proposal review, ER Task |
| F: Goal and task management for owners | **Owner goal and task management**, same key `fn-feature--cap-3f0d8680.md` | renamed; holds UC-GOA-05, UC-GOA-04, four mocks, ER Goal/Task |
| F: Account authentication and session management | **Identity, session and account security management**, same key `fn-feature--cap-fc749882.md` | renamed; one mock, ER AuthSession/Owner |
| R: tasks / goals / auth | same files `fn-rules--cap-81273fd8.md`, `-3f0d8680.md`, `-fc749882.md` | 60 / 25 / **36** rules. Tasks and goals keep their IDs. Auth gained AUT-24 and AUT-25; old AUT-24…34 are now 26…36 |
| UC-TAS-03 Delete task | same key | |
| UC-TAS-02 Create task | **Create owner task**, same key | |
| UC-TAS-04 Mark task state | **Mark a task with a new state**, same key | |
| UC-TAS-05 Update task from task form | **Update task**, same key | |
| UC-GOA-03 Update goal | same | |
| UC-GOA-01 Create owner goal | same | |
| UC-TAS-01 Accept plan proposal to create goal tasks | **Accept AI-proposed plan**, same key | |
| UC-AUT-10 Change account password | same | |
| UC-AUT-05 Authenticate external client login with password | **Sign in with email and password**, same key | |
| Lifecycle: Task, Lifecycle: Goal | same files | |
| Test scenarios: tasks | same file `fn-tests--cap-81273fd8.md` | **52 to 68 rows** (unreachable-guard rows are back) |

Extra groups, reported separately:
- **Lifecycle group:** all five `fn-lifecycle--*.md` pages.
- **Catch-all sample:** `fn-rules--cap-gen.md` now has **113** rules (was 88) and is renumbered. The round-five sample of 40 was mapped **by citation** (same `file:line` and same subject), not by ID. Map (R5 → R6): 01→01, 03→03, 05→05, 07→07, 09→09, 12→12, 14→14, 16→16, 18→18, 20→20, 23→23, 25→25, 27→27, 29→29, 31→31, 34→39, 36→41, 38→43, 40→45, 42→47, 45→51, 47→53, 49→55, 51→58, 53→60, 56→71, 58→74, 60→76, 62→79, 64→81, 67→85, 69→88, 71→90, 73→92, 75→98, 78→103, 80→105, 82→107, 84→109, 86→111.
- **Sniffer rules:** the 25 GEN rules with no round-five counterpart (GEN-33, 34, 35, 37, 38, 48, 57, 62, 64, 65, 66, 67, 68, 69, 70, 72, 77, 83, 86, 93, 94, 95, 96, 101, 102) plus AUT-24 and AUT-25.
- **Overview context map** in `fn-overview.md`.

## C. Totals

### Per page (main sample)

"Old types" = the element types round five counted (prose, summary cells, steps, exception rows, postconditions, rules, use-case rows, lifecycle, tests). "All" adds the new elements (arrows, UI texts, map edges, mocks, ER).

| Page | R5 Stmts | R5 C / W / U / V | R6 all Stmts | R6 all C / W / U / V | R6 old types Stmts | R6 old C / W / U / V | R6 Cite OK / NEAR / WRONG / NONE | Link-only IDs |
|---|---|---|---|---|---|---|---|---|
| F: tasks | 41 | 26 / 3 / 1 / 11 | 92 | 68 / 6 / 2 / 16 | 45 | 27 / 4 / 2 / 12 | 14 / 15 / 2 / 3 | 11 |
| F: goals | 51 | 31 / 0 / 1 / 19 | 135 | 96 / 7 / 1 / 31 | 48 | 31 / 2 / 1 / 14 | 16 / 11 / 9 / 7 | 5 |
| F: auth | 34 | 20 / 8 / 0 / 6 | 75 | 59 / 1 / 0 / 15 | 26 | 21 / 0 / 0 / 5 | 20 / 0 / 2 / 4 | 0 |
| R: tasks | 60 | 34 / 1 / 0 / 25 | 60 | 41 / 1 / 0 / 18 | 60 | 41 / 1 / 0 / 18 | 59 / 1 / 0 / 0 | |
| R: goals | 25 | 18 / 1 / 0 / 6 | 25 | 19 / 1 / 0 / 5 | 25 | 19 / 1 / 0 / 5 | 22 / 3 / 0 / 0 | |
| R: auth | 34 | 21 / 0 / 0 / 13 | 36 | 23 / 0 / 0 / 13 | 36 | 23 / 0 / 0 / 13 | 35 / 1 / 0 / 0 | |
| Delete task | 38 | 25 / 0 / 0 / 13 | 55 | 38 / 4 / 0 / 13 | 39 | 27 / 2 / 0 / 10 | 22 / 2 / 3 / 0 | 14 |
| Create task | 44 | 21 / 7 / 0 / 16 | 54 | 32 / 7 / 0 / 15 | 41 | 23 / 6 / 0 / 12 | 19 / 2 / 3 / 0 | 17 |
| Mark task (list) | 52 | 36 / 1 / 0 / 15 | 66 | 47 / 3 / 0 / 16 | 53 | 39 / 2 / 0 / 12 | 26 / 3 / 3 / 0 | 21 |
| Update task (form) | 52 | 38 / 1 / 0 / 13 | 69 | 53 / 3 / 0 / 13 | 53 | 41 / 2 / 0 / 10 | 29 / 3 / 3 / 0 | 21 |
| Update goal | 39 | 25 / 3 / 0 / 11 | 50 | 37 / 3 / 0 / 10 | 39 | 28 / 3 / 0 / 8 | 18 / 4 / 2 / 0 | 15 |
| Create goal | 25 | 19 / 1 / 0 / 5 | 35 | 28 / 0 / 0 / 7 | 25 | 20 / 0 / 0 / 5 | 10 / 4 / 2 / 0 | 9 |
| Accept plan | 61 | 38 / 3 / 0 / 20 | 71 | 46 / 3 / 1 / 21 | 59 | 39 / 2 / 0 / 18 | 27 / 3 / 3 / 0 | 27 |
| Change password | 31 | 21 / 1 / 0 / 9 | 55 | 40 / 5 / 0 / 10 | 41 | 29 / 4 / 0 / 8 | 22 / 3 / 0 / 0 | 18 |
| Login | 37 | 27 / 4 / 0 / 6 | 56 | 39 / 6 / 0 / 11 | 45 | 31 / 6 / 0 / 8 | 23 / 0 / 1 / 0 | 21 |
| Lifecycle: Task | 12 | 9 / 0 / 0 / 3 | 13 | 10 / 0 / 0 / 3 | 13 | 10 / 0 / 0 / 3 | 9 / 0 / 0 / 4 | |
| Lifecycle: Goal | 7 | 6 / 0 / 0 / 1 | 7 | 6 / 0 / 0 / 1 | 7 | 6 / 0 / 0 / 1 | 5 / 0 / 0 / 2 | |
| Tests: tasks | 104 | 74 / 13 / 0 / 17 | 136 | 97 / 22 / 0 / 17 | 136 | 97 / 22 / 0 / 17 | 0 / 68 / 0 / 68 | |
| **Total** | **747** | **489 / 47 / 2 / 209** | **1090** | **779 / 72 / 4 / 235** | **791** | **552 / 57 / 3 / 179** | **376 / 123 / 33 / 88** (620 classed) | **179** |

UI texts (8) are new elements but carry their own citations, so they are in the citation columns.

### Overall, six rounds

| | Pages | Stmts | Correct | Wrong | Unsupported | Vague | Cite OK | NEAR | WRONG | NONE |
|---|---|---|---|---|---|---|---|---|---|---|
| Round 1 | 16 | 299 | 167 (55.9%) | 62 (20.7%) | 2 (0.7%) | 68 (22.7%) | 168 (56.2%) | 45 (15.1%) | 63 (21.1%) | 23 (7.7%) |
| Round 2 | 17 | 633 | 390 (61.6%) | 87 (13.7%) | 0 | 156 (24.6%) | 432 (68.2%) | 85 (13.4%) | 54 (8.5%) | 62 (9.8%) |
| Round 3 | 18 | 592 | 387 (65.4%) | 83 (14.0%) | 1 (0.2%) | 121 (20.4%) | 396 (66.9%) | 81 (13.7%) | 60 (10.1%) | 55 (9.3%) |
| Round 4 | 18 | 798 | 509 (63.8%) | 123 (15.4%) | 3 (0.4%) | 163 (20.4%) | 544 (68.2%) | 130 (16.3%) | 40 (5.0%) | 84 (10.5%) |
| Round 5 | 18 | 747 | 489 (65.5%) | 47 (6.3%) | 2 (0.3%) | 209 (28.0%) | 490 (65.6%) | 146 (19.5%) | 42 (5.6%) | 69 (9.2%) |
| **Round 6, all elements** | 18 | **1090** | **779 (71.5%)** | **72 (6.6%)** | **4 (0.4%)** | **235 (21.6%)** | | | | |
| **Round 6, old types only** (comparable to R5) | 18 | **791** | **552 (69.8%)** | **57 (7.2%)** | **3 (0.4%)** | **179 (22.6%)** | **376 (60.6%)** of 620 | **123 (19.8%)** | **33 (5.3%)** | **88 (14.2%)** |
| Round 5 without test page | 17 | 643 | 415 (64.5%) | 34 (5.3%) | 2 (0.3%) | 192 (29.9%) | 490 (76.2%) | 94 (14.6%) | 42 (6.5%) | 17 (2.6%) |
| Round 6 all, without test page | 17 | 954 | 682 (71.5%) | 50 (5.2%) | 4 (0.4%) | 218 (22.9%) | | | | |
| Round 6 old types, without test page | 17 | 655 | 455 (69.5%) | 35 (5.3%) | 3 (0.5%) | 162 (24.7%) | 376 (77.7%) of 484 | 55 (11.4%) | 33 (6.8%) | 20 (4.1%) |

### New-element groups (main sample, plus the overview map)

| Group | Stmts | C / W / U / V | % C / % W | Note |
|---|---|---|---|---|
| Exception rows (When + Result) | 106 | 71 / 20 / 0 / 15 | 67.0% / 18.9% | 100 rows on 9 UC pages + 6 on embedded UCs. W are almost all unreachable helper guards and wrong-message rows |
| "Shown to the user" cells | 8 | 7 / 1 / 0 / 0 | 87.5% / 12.5% | Filled on only 8 of 106 rows (4 of 12 use cases). Delete 2, Update task 3, Change password 2, Accept plan 1 (W) |
| Sequence-diagram arrows | 129 | 89 / 9 / 1 / 30 | 69.0% / 7.0% | 12 diagrams. W: 7 unreachable `break` arms, 1 wrong `Note`, 1 wrong filter message. U: "Accept AI-proposed plan" |
| Feature-map edges | 53 | 43 / 1 / 0 / 9 | 81.1% / 1.9% | tasks 16 (all C), goals 10 (9 C, 1 V), auth 27 (18 C, 1 W, 8 V) |
| ER attributes | 39 | 39 / 0 / 0 / 0 | 100% / 0% | Task x2, Goal, AuthSession, Owner: every column, type and key matches `models.py` |
| ER relations | 2 | 1 / 1 / 0 / 0 | | Task–Goal cardinality W; Owner–AuthSession C |
| Mock screen elements | 45 | 41 / 2 / 0 / 2 | 91.1% / 4.4% | 2 W = the invented "Mark" button (on two pages). 2 V = button labels "Update task", "Create owner task" (real: "Save task" / "Create task"). No wrong control type otherwise |
| Mock screen rules | 23 | 7 / 1 / 0 / 15 | 30.4% / 4.3% | 11 V are raw code (`disabled`, `!liveGoal.isFetching`, `refreshing`, `!ready \|\| change.isPending`); 4 V are "+6" or rules with no business wording (GEN-02 "Password.mismatch", GEN-09, GEN-112); 1 W = goal-title rule on the task-title field |
| Overview context map (group only) | 15 | 9 / 0 / 0 / 6 | 60.0% / 0% | Every edge from the generic "User" actor is V |
| Sniffer rules on rules pages | 27 | 23 / 0 / 0 / 4 | 85.2% / 0% | GEN 25 (21 C, 4 V: GEN-64 internal read bound, GEN-68 duplicate of TAS-06, GEN-72 duplicate of GEN-20, GEN-101 duplicate of TAS-03); AUT-24, AUT-25 C |
| Sniffer rules referenced on sampled UC pages | 8 | 4 / 2 / 0 / 2 | | Login: AUT-24 C, GEN-57 W, GEN-77 V. Change password: AUT-25 C, GEN-48 C, GEN-57 C, GEN-77 W, GEN-83 V |
| Actor cells on UC pages | 12 | 12 / 0 / 0 / 0 | 100% / 0% | Each matches the route guard (`require_workspace_write`, `observer_read`, account write, anonymous login) |
| "Who uses it" lines | 6 | 0 / 0 / 0 / 6 | | "Signed-in user", "User" on each feature page |
| Actor edges in F: auth map | 10 | 8 / 0 / 0 / 2 | | `Signed-in user` → Google status / Google start: those endpoints have no account guard for status, and start is anonymous for login (V) |

**How many sampled rules are new.** R: auth has 2 new rules of 36. The GEN page has 25 new rules of 113. The 40-row catch-all sample, mapped by citation, contains none of them, so they are classed in their own group above. Of the 8 references to new sniffer rules on sampled UC pages, 2 are W (rules attached to an endpoint that does not run them or remaps their error).

### Separate groups

| Group | Round | Stmts | C / W / U / V | % C / % W | Cite OK / NEAR / WRONG / NONE |
|---|---|---|---|---|---|
| Lifecycle pages (all 5) | R5 | 52 | 33 / 6 / 0 / 13 | 63.5% / 11.5% | 32 / 2 / 0 / 18 |
| Lifecycle pages (all 5) | **R6** | **53** | **33 / 7 / 0 / 13** | **62.3% / 13.2%** | **34 / 1 / 0 / 18** |
| — Task | R6 | 13 | 10 / 0 / 0 / 3 | | 9 / 0 / 0 / 4 |
| — Goal | R6 | 7 | 6 / 0 / 0 / 1 | | 5 / 0 / 0 / 2 |
| — Owner | R6 | 12 | 7 / 1 / 0 / 4 | | |
| — AccountDeletionOperation (phase) | R6 | 7 | 1 / 4 / 0 / 2 | | unchanged |
| — AccountDeletionOperation (status) | R6 | 14 | 9 / 2 / 0 / 3 | | unchanged |
| Catch-all sample (40, mapped by citation) | R5 | 40 | 24 / 0 / 0 / 16 | 60.0% / 0% | 38 / 2 / 0 / 0 |
| Catch-all sample (40, mapped by citation) | **R6** | **40** | **27 / 0 / 0 / 13** | **67.5% / 0%** | not re-checked line by line |

**Reading the numbers:**
- **On comparable elements, correct is up 4.3 points (65.5% to 69.8%) but wrong is up too (6.3% to 7.2%; 47 to 57 W).** Vague fell from 28.0% to 22.6%. The fall in vague comes from filled calculations, restored conditions, and real Goal sentences on two goal use cases.
- **The rise in wrong is mostly a regression.** The unreachable lock/reconcile/lookup guards that round five removed are back as exceptions, as `break` arms in the new diagrams, and as test rows (52 to 68). Those guards alone give 28 of the 72 W.
- **The new elements are mostly accurate.** ER attributes are all correct. Feature-map edges are 81% C. Mock elements are 91% C. Their weak point is the rules shown in mocks (11 of 23 raw code) and the overview map's generic "User".
- **UI texts are rare.** Only 8 of 106 exception rows say what the user sees, and one of the 8 is wrong.
- **Citations: OK fell (65.6% to 60.6%) and NONE rose (9.2% to 14.2%),** because the rules lists on UC pages lost their citations and screens rows have none. WRONG is about the same (5.6% to 5.3%).

## D. Status of round-five items

### Fixed in round six

| R5 item | What changed | Evidence |
|---|---|---|
| E-1a unknown goal on create/update task hidden as internal | "Goal link is missing or foreign" is a listed exception again on Create (E3), Mark (E4), Update (E4) | `modules/tasks/public.py:459-461, 582-588`, `modules/goals/public.py:449-450` |
| E-1b goal missing hidden on update goal / accept plan | Restored as E2 on both | `modules/goals/public.py:400-401` |
| E-1c change password 401 and current-password check | 401 rows restored. Step 5 and E10 check the current password, with UI text "The current password is incorrect." New sniffer rule AUT-25 | `core/auth/routes.py:670-671`, `locales/account.json:30` |
| E-2 idempotency steps on create task | Gone from the main flow | `modules/tasks/public.py:462-464` |
| E-3 UC-GOA-01 step 4 | Now "rejects any task link" | `modules/goals/public.py:548-549` |
| E-5 empty calculations | BR-TAS-54…58, 60, GOA-24, AUT-36, GEN-105 now give the formula | `modules/goals/public.py:296-302`, `modules/tasks/public.py:438, 515-522`, `core/auth/routes.py:225-227` |
| E-6 lost conditions | GEN-41 and GEN-43 (old 36/38) carry their condition again | `core/auth/public.py:69-70, 347-348` |
| E-7 change-password sessions | Step 7 now says all sessions end and one is issued; Postcondition is still vague | `core/auth/routes.py:676-688` |
| E-8 / R3-E2 "External client" | Gone. Login actor is "Visitor" | `core/auth/routes.py:294-295` |
| G1/G3 goal and task field rules | New sniffer rules GEN-33/34/35: manual_progress and status cannot be cleared | `modules/goals/schemas.py:88-89`, `modules/tasks/schemas.py:74-75` |
| Goal sentences on goal use cases | UC-GOA-01 and UC-GOA-03 have real Goal sentences | |
| Conflict text on the task form | UC-TAS-05 E6-E8 show "This task changed elsewhere. Your draft is retained…" | `web/tasks/task-form.tsx:146` |

### Still there

| R5 item | Where now | Evidence |
|---|---|---|
| N2 login "12 to 128" | UC-AUT-05 E11 | `core/auth/schemas.py:62`; `core/auth/recovery.py:30-31` |
| N10 "repeat a task link" | UC-GOA-03 E7, BR-GOA-18 | `modules/goals/public.py:612-614` |
| N15b filter message | UC-TAS-06 break, E1, BR-TAS-48 | `modules/tasks/routes.py:99-107` |
| N15c proposal due XOR message | UC-TAS-01 E14, BR-TAS-39, test 01-15 | `modules/goals/schemas.py:194-195` |
| N15d raw label list | UC-TAS-06 step 1 "['Review current task', 'fetch tasks']" | `web/tasks/task-list.tsx` |
| N4 / E7 create "may update the goal" | Side effects, step 10, postcondition | `modules/goals/public.py:519-528` |
| Backoff as main step | UC-AUT-05 step 9 | `core/auth/routes.py:218-227` |
| R3-E3 "AI-proposed" | UC-TAS-01 title, F: tasks and F: goals prose, sequence arrow | `modules/goals/tools.py:3` |
| R3-E8 accept plan side effect "Task" only | Goal effects still absent | `modules/goals/public.py:1089-1102` |
| Account-deletion lifecycle errors | phase and status pages unchanged | `core/auth/deletion_cleanup.py:201-238`, `core/auth/deletion_worker.py:85-86` |
| G5 permission meaning | still "Requires workspace write" with no explanation | `core/workspaces/dependencies.py:158-168` |

### New or regressed in round six

| Item | Where | Evidence |
|---|---|---|
| Unreachable guards back as exceptions and test rows | TAS-29, TAS-30 on Delete/Create/Mark/Update; lookup ≤100 on Update goal, UC-GOA-04/05; test rows 52 → 68 | `modules/tasks/public.py:377, 916-917`, `modules/goals/public.py:432-433, 497-498` |
| Invalid-email and 55P03 exceptions on login and change password | UC-AUT-05 E6-E8, UC-AUT-10 E6-E7, sequence break | `core/auth/routes.py:352-364, 375-385, 650-695` |
| Delete task Goal sentence back to a template | "The system updates Task." | |
| Delete diagram Note "status set from request" | UC-TAS-03 | `modules/tasks/public.py:795-832` |
| Invented "Mark" button in the Task list mock | F: tasks, F: goals | `web/tasks/task-list.tsx` |
| ER Task–Goal cardinality | F: goals | `modules/tasks/models.py:95` |
| Owner lifecycle "records do not state what triggers this return to active" | `fn-lifecycle--Owner.md` (round-four #9 returned) | `core/auth/recovery.py:30-81` |
| Accept plan E17 UI text | "Goal revision conflict…" | `modules/goals/routes.py:36-58`, `core/errors.py:357-370` |
| Rule IDs renumbered (auth, GEN) | IDs on UC pages no longer match round five | |
| Prose "A single filter can reference at most 100 unique IDs" | F: tasks | `modules/tasks/schemas.py:39-40` |
| Feature map "change password R Owner" | F: auth | `core/auth/routes.py:676-688` |

## E. Every W (main sample, then lifecycle)

| # | Page | Statement | What the code says | Evidence |
|---|---|---|---|---|
| 1 | Delete task | Sequence `Note over d2: status set from request` | Delete never takes a status. It keeps status and `completed_at`, sets `deleted_at`, revision +1. | `modules/tasks/public.py:795-832` |
| 2 | Delete task | Sequence `break` "A task mutation may link at most two di…" | Delete locks only the stored `goal_id`. One goal; the guard cannot fire. | `modules/tasks/public.py:377, 795-802`; `modules/goals/public.py:432-433` |
| 3 | Delete task | E2 same rejection (BR-TAS-29) | Same as 2. | same |
| 4 | Delete task | E7 "Task progress reconciliation is bounded to two goals" (BR-TAS-30) | Delete reconciles one goal. | `modules/goals/public.py:497-498` |
| 5 | Create task | "Side effects (conditional): Goal" | A new task is never a milestone. The goal changes only if its stored progress was stale. | `modules/goals/public.py:519-528` |
| 6 | Create task | Sequence `break` "at most two distinct goals" | Create locks one goal. | `modules/tasks/public.py:459-461, 377` |
| 7 | Create task | Step 10 "may update the Goal record" | Same as 5. | `modules/goals/public.py:519-537` |
| 8 | Create task | E2 "at most two distinct goals" | Same as 6. | `modules/goals/public.py:432-433` |
| 9 | Create task | E6 "reconciliation is bounded to two goals" | One goal. | `modules/goals/public.py:497-498` |
| 10 | Create task | Postcondition "may update the Goal record" | Same as 5. | `modules/goals/public.py:535-537` |
| 11 | Create task | BR-TAS-10 "Invalid task materialization idempotency scope" listed without qualifier | `create_task` never passes an idempotency key; the check is skipped. | `modules/tasks/public.py:410-426, 462-464` |
| 12 | Mark task | Sequence `break` "at most two distinct goals" | Update locks `[locator, requested]` through `sorted({…})`: at most 2 distinct goals. | `modules/tasks/public.py:377, 582-588` |
| 13 | Mark task | E3 same | Same. | same |
| 14 | Mark task | E14 "reconciliation is bounded to two goals" | At most 2 goals reach reconcile. | `modules/goals/public.py:497-498` |
| 15 | Update task | Sequence `break` "at most two distinct goals" | Same as 12. | `modules/tasks/public.py:377, 582-588` |
| 16 | Update task | E3 same | Same. | same |
| 17 | Update task | E14 "reconciliation is bounded to two goals" | Same as 14. | `modules/goals/public.py:497-498` |
| 18 | Update goal | E7 "… or repeat a task link" | Task IDs are de-duplicated before the check. | `modules/goals/public.py:612-614`; `modules/tasks/public.py:942-943` |
| 19 | Update goal | E10 "Linked task lookup … at most 100 unique" | The lookup gets de-duplicated IDs already bounded by the schema; cannot fire. | `modules/tasks/public.py:916-917`; `modules/goals/schemas.py:55-58` |
| 20 | Update goal | BR-GOA-18 "… or repeat a task" | Same as 18. | same |
| 21 | Accept plan | E14 "due_date and due_at are mutually exclusive" | The proposal validator runs first: "proposal due_date and due_at are mutually exclusive". | `modules/goals/schemas.py:194-195` |
| 22 | Accept plan | E17 "Shown to the user": "Goal revision conflict. No new acceptance was replayed…" | `TaskConflict` is not caught by the goals `_call`; it becomes a generic 500. The UI shows "Could not accept this proposal. Review the current goal and try again." | `modules/goals/routes.py:36-58`; `core/errors.py:357-370`; `web/goals/proposal-review.tsx:117` |
| 23 | Accept plan | BR-TAS-39 listed (task due-XOR message) | Same as 21. | `modules/goals/schemas.py:194-195` |
| 24 | Change password | Sequence `break` "Invalid email identifier" | `change_password` never normalizes an email. | `core/auth/routes.py:650-695` |
| 25 | Change password | E6 "Invalid email identifier" (length/whitespace/@) | Same as 24. | `core/auth/public.py:29-34`; `core/auth/routes.py:650-695` |
| 26 | Change password | E7 "Invalid email identifier" (local part/domain) | Same as 24. | `core/auth/public.py:36-37` |
| 27 | Change password | BR-GEN-63 listed | Same as 24. | same |
| 28 | Change password | BR-GEN-77 listed | Same as 24. | same |
| 29 | Login | Step 9 "calculates a delay before responding" | Backoff applies after a failure only; success clears the counters. | `core/auth/routes.py:218-227` |
| 30 | Login | E6 "Authentication state changed; retry the request" (55P03) | Login turns lock contention into 503 "Sign-in is temporarily busy; retry shortly". | `core/auth/routes.py:375-385, 437-439` |
| 31 | Login | E7 "Invalid email identifier" | Login catches it and returns 401 "Email or password is incorrect". | `core/auth/routes.py:352-364` |
| 32 | Login | E8 "Invalid email identifier" (local part/domain) | Same as 31. | same |
| 33 | Login | E11 "password 12 to 128" | Login password is 1-128. 12-128 is recovery/enrollment only. | `core/auth/schemas.py:62`; `core/auth/recovery.py:30-31` |
| 34 | Login | BR-GEN-57 listed | Same as 30. | `core/auth/routes.py:375-385` |
| 35 | F: tasks | Prose "A single filter can reference at most 100 unique IDs" | The 100-unique bound is on `entity_ids` of TaskCreate, not on a filter. | `modules/tasks/schemas.py:39-40` |
| 36 | F: tasks | UC-TAS-06 sequence `break` "instant filters must include a timezone offset" | The route catches it and returns "Invalid task filters". | `modules/tasks/routes.py:99-107` |
| 37 | F: tasks | UC-TAS-06 step 1 "chooses \"['Review current task', 'fetch tasks']\"" | Not a user choice; a raw list of labels and a fetch. | `web/tasks/task-list.tsx` |
| 38 | F: tasks | UC-TAS-06 E1 (filter message) | Same as 36. | same |
| 39 | F: tasks | UC-TAS-06 BR-TAS-48 listed | Same as 36. | same |
| 40 | F: tasks | Task list mock "Mark {title} {state}" `button (primary)` | No such button. Completion is the checkbox only. | `web/tasks/task-list.tsx` (checkbox `disabled={isAdminViewer\|\|pending}`) |
| 41 | F: goals | UC-GOA-05 sequence `break` "Linked task lookup…" | Cannot fire (as 19). | `modules/tasks/public.py:916-917` |
| 42 | F: goals | UC-GOA-05 E2 same | Same. | same |
| 43 | F: goals | UC-GOA-04 sequence `break` same | Same. | same |
| 44 | F: goals | UC-GOA-04 E1 same | Same. | same |
| 45 | F: goals | Task form mock, Title rule BR-GOA-06 (goal title) | The task title rule is in the task schema. | `modules/tasks/schemas.py:18` |
| 46 | F: goals | Task list mock "Mark" button | Same as 40. | `web/tasks/task-list.tsx` |
| 47 | F: goals | ER `Task }o--\|\| Goal` | `goal_id` is nullable: a task has zero or one goal. | `modules/tasks/models.py:95` |
| 48 | F: auth | Feature map "change password" `R` Owner | Change password writes the owner's password hash. | `core/auth/routes.py:676-688` |
| 49 | R: tasks | BR-TAS-48 message | Same as 36. | `modules/tasks/routes.py:99-107` |
| 50 | R: goals | BR-GOA-18 "or repeat a task" | Same as 18. | `modules/goals/public.py:612-614` |
| 51-58 | Tests | Scenario rows TS-UC-TAS-03-03, 03-08, 04-04, 04-15, 05-04, 05-15, 02-03, 02-07 (≤ 2 goals, reconcile ≤ 2) | Guards cannot fire on these endpoints (as 2, 4, 6, 9, 12, 14). | `modules/tasks/public.py:377`; `modules/goals/public.py:432-433, 497-498` |
| 59 | Tests | TS-UC-TAS-01-15 expects "due_date and due_at are mutually exclusive" | Same as 21. | `modules/goals/schemas.py:194-195` |
| 60 | Tests | TS-UC-TAS-01-16 expects "goal_id must identify an active goal…" | Accept checks status first: "Plan proposals can only be accepted by an active goal". | `modules/goals/public.py:1016-1019` |
| 61 | Tests | TS-UC-TAS-01-18 expects "Goal revision conflict…" | Same as 22. | `modules/goals/routes.py:36-58` |
| 62 | Tests | Coverage "—" on 02-01 (create main flow) | Test exists. | `tests/unit/modules/tasks/test_schemas.py:28` |
| 63 | Tests | Coverage "—" on 02-02 (create due XOR) | Test exists. | `tests/unit/modules/tasks/test_schemas.py:57` |
| 64-65 | Tests | Coverage "—" on 04-02, 05-02 (empty patch) | Test exists. | `tests/unit/modules/tasks/test_schemas.py:96` |
| 66-67 | Tests | Coverage "—" on 04-13, 05-13 (title cleared) | Test exists. | `tests/unit/modules/tasks/test_schemas.py:103` |
| 68-69 | Tests | Coverage "—" on 04-10, 05-10 (update due XOR) | Test exists. | `tests/unit/modules/tasks/test_schemas.py:113` |
| 70 | Tests | Coverage "—" on 01-02 (proposal due offset) | Test exists. | `tests/unit/modules/goals/test_schemas.py:136, 141` |
| 71 | Tests | Coverage "—" on 01-15 (proposal due XOR) | Test exists, with the proposal message. | `tests/unit/modules/goals/test_schemas.py:149, 155` |
| 72 | Tests | Coverage "—" on 06-01 (list main flow) | Test exists. | `tests/unit/modules/tasks/test_scope.py:65` |
| L1 | Lifecycle: Owner | "The records do not state what triggers this return to active" | Bootstrap recovery re-activates account 1. | `core/auth/recovery.py:30-81` |
| L2-L5 | Lifecycle: deletion phase | Only "complete"; "from any earlier state"; "no other state changes"; diagram `ANY --> complete` | Real phase sequence; `complete` only after `verify`. | `core/auth/deletion_cleanup.py:178, 201-238` |
| L6-L7 | Lifecycle: deletion status | Diagram `ANY --> running`, `ANY --> succeeded` | `running` only from queued/failed; `succeeded` excluded from retry. | `core/auth/deletion_worker.py:85-86, 130-136` |

Minor, outside the sample: BR-GEN-87 "Task export … record kind is not goals" still cites `modules/goals/public.py:173-174`; the task check is `modules/tasks/public.py:224-225`.

## F. Lifecycle group and catch-all sample

### Lifecycle

| Page | Stmts | C / W / U / V | Change since R5 |
|---|---|---|---|
| Task | 13 | 10 / 0 / 0 / 3 | BR-TAS-54 added (C, formula). Change sentence still right (`modules/tasks/public.py:508`). |
| Goal | 7 | 6 / 0 / 0 / 1 | Unchanged. Still no change section, though Update goal sets status freely (`modules/goals/public.py:701-703`). |
| Owner | 12 | 7 / 1 / 0 / 4 | New sentence on what triggers the return to active (W, L1). BR-GEN-82 raw (V). |
| Deletion phase | 7 | 1 / 4 / 0 / 2 | Unchanged. |
| Deletion status | 14 | 9 / 2 / 0 / 3 | Unchanged. |
| **Total** | **53** | **33 / 7 / 0 / 13** | Cite OK 34, NEAR 1, NONE 18 |

### Catch-all sample (40 rows, mapped by citation)

| R6 rules | Class | Note |
|---|---|---|
| GEN-01, 07, 12, 16, 18, 25, 27, 29, 39, 45, 47, 51, 53, 60, 74, 76, 79, 81, 85, 88, 90, 92, 103, 109 | C x24 | same subjects as R5's C rows |
| GEN-41, 43 | C x2 | condition restored (was V) |
| GEN-105 | C | calculation now filled (was V) |
| GEN-03, 05, 14, 23, 107, 111 "custom check / required format / value limit" | V x6 | |
| GEN-09 raw key, GEN-20 unscoped 12-128, GEN-31 vague | V x3 | |
| GEN-55, 58 raw conditions | V x2 | |
| GEN-71, 98 internal guards | V x2 | |
| **Total** | **40: C 27, W 0, U 0, V 13** | R5: C 24, V 16 |

The sniffer rules (25 GEN) are classed in their own group in section C: 21 C, 4 V, 0 W.

## G. The ten most damaging remaining problems, by cause

Each item is one cause in the generator's output, with the number of statements it produces in this audit.

1. **Guard reachability is judged per helper, not per caller.** Shared lock, reconcile and lookup guards are copied onto every use case that calls the helper, even where the caller's arguments make them impossible (≤ 2 distinct goals, one goal on create/delete, de-duplicated IDs). They appear as exception rows, `break` arms and test rows. **28 W** (items 2-4, 6, 8-9, 12-20, 41-44, 50, 51-58).
2. **The message shown is the inner check's message, not the one the user gets.** Validator order, route `try/except` remapping and uncaught exception types are not followed (proposal due XOR, filter message, active-goal check, TaskConflict → 500). **10 W** (21-23, 36, 38-39, 49, 59-61).
3. **Sniffer guards are attached by module, not by call path.** New email and lock rules from `core/auth/public.py` and `_lock_owner_session` are attached to endpoints that never call them, or that catch them and return another status. **9 W** (24-28, 30-32, 34), plus 2 V references.
4. **The test page's coverage column ignores existing unit tests.** Schema tests that match the scenario by name and message are not linked. **11 W** (62-72).
5. **Account-deletion and owner lifecycle pages are built from string matches, not from the state machine.** The phase list, "ANY →" edges and the owner trigger sentence. **7 W** (L1-L7; outside the main total).
6. **Diagram, ER and mock items are derived from names or field patterns, not from what the endpoint reads and writes.** Delete Note "status set from request", ER cardinality ignoring `nullable`, "R" for a password write, a goal-title rule on a task field, and an invented "Mark" button from the checkbox's aria label. **6 W** (1, 40, 45-48).
7. **Effects and checks that the create path never runs are kept.** "May update the goal" three times and the unqualified idempotency rule. **4 W** (5, 7, 10, 11).
8. **Template sentences stand in for content.** "The system updates Task." / "not stated" as Goal on 10 of 12 sampled use cases, and template triggers ("Mark {title} {state}"). **13 V**.
9. **Raw code is shown as a rule.** Mock rules (`disabled`, `!liveGoal.isFetching`, `refreshing`, `!ready || change.isPending`) and raw conditions in rule lists. **11 V** in mock rules alone.
10. **Old text is carried without re-reading the cited code.** Login "12 to 128", backoff as a main step, the raw label list in UC-TAS-06 step 1, and "a single filter … 100 IDs". **4 W** (29, 33, 35, 37).

## H. What could not be checked

- **Runtime behaviour.** Lock races ("Task link changed during update"), 55P03 timing, Redis attempt counters and backoff timing were read from code only, not run.
- **Rendered UI.** Mock control types, labels and disabled rules were checked against the TSX and locale files, not in a browser. Translated labels were read from `locales/en-us/`.
- **Every citation line.** Citation classes were set from the cited file and range and the cases seen while reading; not every range was re-opened. Diagram-level citations (arrows, map edges, mocks, ER) were not classed per statement. The catch-all citations were not re-checked.
- **Rule IDs across rounds.** Auth and GEN rules were renumbered, so BR IDs on UC pages cannot be compared to round five by ID. The catch-all was mapped by citation instead; the 25 new GEN rules have no round-five counterpart.
- **Pages outside the sample** (other use cases, other rules pages, other test pages) were not counted. `fn-overview.md` was counted only for its context map.
