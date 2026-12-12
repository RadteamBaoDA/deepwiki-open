# Accuracy audit, developer pages slice13 (design wiki, after wave Y13; closing audit of the developer track)

Source of truth: clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c`.
Pages: `slice13-design_pages/` (15 pages, engine v2, comprehensive, partial run as slice12). Pre-check text: `pre_check_pages` of `slice13-design_run_report.json` (dumped to scratch and diffed line by line against the final pages).
Method: as `accuracy-audit-developer-slice12.md`. Unit = one sentence, table row or Mermaid edge. Headings, code blocks, file lists and Sources lines are not units. C correct, W wrong (contradicted by source), V vague or unverifiable (meta, navigation, table intros, near-duplicates, broken text, "AI-proposed"). Counts by hand, about ±5 %. A wrong sentence repeated is W at each site, listed once as an item. Slice12 evidence is reused where the same claim reappears.
Audit date: 2026-12-11. Read only. No `.env` read. No page, repo or code changed. This file is the only output; written page by page.

Run facts (controller, `slice13-design_run_report.json`): 178 s, 15/15 pages, largest prompt 7,959 tokens; `removed_units` 97 (sources-merge 41, meta 30, label 12, duplicate 5, guard 3, identifier 2, sources 1, dangling 1, verb 1, stored 1); `rewritten_units` 0; `truncated_tails` 4 (architecture config row, modules-goals `_admit` error sentence, configuration repair "Sources: none in context", overview task-table row); issues overview `retried_repetition` + `tail_cut`, architecture `retried_empty` + `tail_cut`, modules-goals `tail_cut`, web goals `retried_repetition`, configuration `tail_cut` + `no_citation_section:Build and Deployment`. Citations 906: file 100 %, range 100 %, names 86.9 % (8 problems, Task 3 end).

Removed-unit numbers below (#1-#97) are the order of `removed_units`. Line numbers are lines in `slice13-design_pages/<page>.md`.

## Task 1: page-by-page scoring

### overview.md (n 93: C 83 / W 1 / V 9)

Removals: 2 label (#1, #2, right: `[C1]() [C2]()`, `[C1]() [C6]()` raw-label Sources lines under the two Purpose paragraphs), 1 sources (#3, right: the "·  ·  ·" separator residue of the layout Sources line), 8 meta (#4-#11, right as meta; #6 and #10 are clause-level and left tails, see broken text). Tail cut 1: the goal/task table cut at "| Task | PATCH | /api/v1/tasks/{task_id} | `update" (the PATCH and DELETE task rows and the table's Sources line are gone). `retried_repetition`. No diagram removal (slice12 #6-#8 shape does not arise: the layout diagram was not written this run).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :38 | "Each module owns its public service, REST routes, agent tools, descriptor, and erasure metadata" (about `modules/`) | Of the 23 packages under `modules/`, only `automations`, `goals`, `tasks` have `tools.py` (no other module registers tools; `grep ToolRegistry`), `knowledge` has only `public.py`, `mcp_widgets` only `descriptor.py`, `export` and `model_gateway` have no `public.py`/`erasure.py`. True of the two snapshot modules only. Same family as slice12 item E ("Each package exposes a public entry point", `core/`): a snapshot-to-repo generalization, new wording, now on `modules/`. |

V: `:22` "… review and accept AI-proposed goal plans" and `:118` "accepts an AI-proposed plan" (AI unverified, 2 sites); `:26` and `:158` navigation; `:43` "Their folders are not described here." (dangling tail of clause-level meta #6, "The web UI modules … are not covered by the provided context, so"; "Their" has no antecedent and now reads as the two backend modules); `:74` "This section does not link to them." (tail of clause-level meta #10, "The context does not name the flow pages, so"; "them" has no antecedent); `:110`, `:111` diagram edges `recover_account_deletions --> accept_account_deletion` and `--> account_deletion_status` (the job re-drives accepted operations and purges expired receipts, `deletion_worker.py:166-202`; it calls neither route); `:140` "Read it first to see how the auth API starts a session." (`csrf` issues a CSRF token; sessions start in `login`/`google_callback`/`create_owner`).

Checked and correct (examples): Purpose sentence 2 and paragraph 2; layout (`core/` package, four `core/auth` file bullets, goals and tasks file bullets; tasks router prefix `/api/v1/tasks`); 9 config rows (`dependencies.py:18`, `:20`; `routes.py:67`, `:176-178`; `deletion_routes.py:31`, `:33`; `GOAL_EXPORT_PAGE_BYTES = 16_777_216` `goals/public.py:115`); CSRF validator (`expires_at <= now or expires_at > now + CSRF_MAX_AGE_SECONDS`, `compare_digest` on token and signature, `dependencies.py:63-77`); SHA-256 token digests (`_hash` `:44-46`); sign-in paragraph and all 15 auth rows (`routes.py:234`-`:1256`); deletion paragraph (`CronSpec(recover_account_deletions, 30, run_at_startup=True)` `apps/worker/main.py:529`; retry action in the settings UI); diagram `preview → accept → status`; CRUD sentence, idempotent acceptance, milestone reconciliation by stored `task_id` (`reconcile_task_milestone` `goals/public.py:487-536`); 9 goal/task rows; technology (HKDF-SHA256 `derive_key` `dependencies.py:25-35`, 401/403 `HTTPException`); Where to Start (CSRF cookie; deletion router prefix `/api/v1/auth/account`, `verify_password` recheck, receipt cookie, `no-store`, 404 `deletion_receipt_unavailable` `deletion_routes.py:30-147`; `_call` 404/409/422 with `current_revision` `goals/routes.py:38-59`; `_current_entity_projection`; the five tools and `_writer` → `run_approved_write` `tools.py:87-100`; `_to_task_read` `tasks/public.py:279-281`).

Fixed vs slice12: W (E) "Each package exposes a public entry point" is gone from `core/` (but the same generalization is written on `modules/`, above). The rewrite "In the UI, `onClick` triggers …" is gone (no rewrite this run). "It groups due dates by local day" (V) is gone. The account-deletion flow paragraph is back (slice12 lost it as a tail cut). The slice12 V "tasks module also has REST routes" is gone. No `apps/web/modules` anywhere (no web layout prose this run).

Broken text: `:43`, `:74` dangling tails of clause-level meta (above; Y13 item 4's strict-opener follow-up does not cover "Their …"/"This section …" inside the same sentence's kept half). `:48-49` the Build/Run section opens with two blank lines and a bare table (intro #7/#8 removed; #8 "The context does list the runtime constants …" was a true table intro). `:130` the goal/task table ends at `get_task` with no Sources line (tail cut). `:76` the Main Flows Sources line (`goals/public.py:1-1262`) now hangs under the one-line tail `:74`. The Purpose paragraphs `:22`, `:24` have no Sources line (their raw-label lines #1, #2 removed, no repair).

### architecture.md (n 167: C 150 / W 2 / V 15)

Removals: 6 label (#12-#17, right: inline `[C1][C2]`, `[C6][E9][E4][E7][E2]`, `[E1][E4]` and their three `[C1]()`-style Sources lines in Purpose), 2 meta (#18 "The component diagram is already on the page …", right; #19 its Sources line, right as cleanup, the same six cites stand under the call-path bullets `:44`), 4 duplicate (#20 twin `:36`, #21 twin `:36`, #22 twin `:71`, #23 twin `:71`, all right; Purpose keeps one sentence per idea), 1 identifier (#24 "The generated `http_endpoints` table lists …", right, V meta), 1 sources-merge (#25, see Task 4 item 3). Tail cut 1: the cross-cutting config table cut at "| `RECEIPT_COOKIE` | …" (2 rows left). `retried_empty`. Purpose now has a repair-written Sources line `:32` (eight whole-file cites; the pre-check had only raw labels).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :179 | "Session persistence stays private to the auth module." | Item A (slice11 item 2, slice12 A; carry-over, seventh run): `AuthSession`/`Owner` from `core.auth.models` are imported by 25 files outside `core/auth`, and `modules/tasks/public.py:25` (in the snapshot) imports `Owner`. One site this run on this page (slice12 had two). |
| :198 | "Goal data is read in three places." (then `ProposalReview`, `ProposalReview.refreshCurrentGoal`, `list_deadlines_within`) | The goal record is read by `list_goals`/`get_goal`/`export_page` and the routes and tools on the backend, and by `fetchGoals` (`goal-list.tsx`), `fetchGoalsByIds` and `getGoal` in `goal-detail.tsx:289`, `:328`, `goal-form.tsx:277` on the web (slice12 web goals evidence). The count is the row count of the context's access table, stated as a fact about the code. New; same shape as slice12 F (a count taken from a generated table). |

V: `:26` "… review AI-proposed goal plans", `:71` "… `acceptPlan` to accept an AI goal plan", `:125` "accepts an AI-proposed plan" (AI unverified, 3 sites); `:38` and `:75`, `:185`, `:214` (third sentence) list/table intros; `:41` bullet "Task REST routes delegate to the tasks public facade (`create_task_in_uow`, `delete_task`, …)" (the routes call `public.create_task`, `tasks/routes.py:129`, which calls `create_task_in_uow`; the example is one level off); `:71` "the deletion screen also depends on the JSON export route before it submits the deletion" (a download link, `account-deletion.tsx:42-53`; as slice11/12 architecture V); `:182` "Each module declares its erasure settings in its descriptor." (whole-repo; `modules/export/descriptor.py` declares none; true of the snapshot); `:193` row "Account Deletion Request | `core/auth/deletion_cleanup.py`" (the record is `AccountDeletionOperation` in `deletion_models.py`; `deletion_cleanup.py` holds the erasure stages the Notes cell names); `:230` "the edit form and the delete dialog are guarded for non-admin viewers" (slice9-12 V wording); `:234` "Agent tools are gated by configuration rather than by route guards." (the gate is the `tasks.write` permission, which the next sentence states; as slice8-12); `:242` both intro sentences (the table was cut after 2 rows, so "the deletion receipt cookie, login throttling, owner lock waits, and export and revision limits" name rows that are not there).

Checked and correct (examples): Purpose (split, divide by feature, web via client functions, "never reaches the persistence models"); Components paragraph and 4 of 5 call-path units (goal routes → facade; `delete_goal` → `detach_goal_tasks`; `reconcile_task_milestone` callback; `csrfHeaders` on mutating calls); 4 generated diagram edges; dependency paragraphs (client function lists; 15 contract rows incl. `usePreferencesSave` PUT `/api/v1/settings/preferences` `preferences-dialog.tsx:404-410`; `request.app.state.settings`, `_hash`, `get_active_account` → `resolve_workspace_context` and default workspace `public.py:57-109`; `reconcile_task_milestone` lazy import of tasks `linked_task_completion` and `scope.workspace_id` `goals/public.py:487-509`); all five endpoint paragraphs and all 29 table rows (`@router` lines in `routes.py`, `deletion_routes.py`, `goals/routes.py`, `tasks/routes.py`); data paragraphs (`Goal` private, JSONB + check/unique constraints `goals/models.py:42-81`; `revision=1`, `expected_revision`; `accept_plan` manifest keys and replay; `Task` docstring "deletion tombstone so accepted proposal identities remain replayable … Workspace identity is mandatory" `tasks/models.py:24-32`; auth constraints `ck_owner_normalized_email`, `ck_owner_account_state`, `fk_owner_owned_default_workspace` `core/auth/models.py:29-45`; `revalidate_account_session` token hash + `expires_at > now` + `get_active_account` `public.py:128-155`; 8 erasure stages, `ErasureProgress`, `AccountErasureStageError`, `account_erasure_tables` `deletion_cleanup.py:57`); entity rows incl. `revalidate_owner_session` (`public.py:112`) and "owner ID 1 is required for demo seeding" (`get_demo_owner_id` "Demo seeding requires the configured owner account" `public.py:158-163`); 3 access rows; guards (`require_account` `deletion_routes.py:62`, `require_account_write` `:89`); 11 access-level rows; checkbox `disabled={isAdminViewer || toggleMutation.isPending}` (`task-list.tsx:184`); `tasks.write` (`tools.py:162`); `update_task` scope, `deleted_at` null, `with_for_update()`, `expected_revision`; 2 config rows.

Fixed vs slice12: W (F) "36 HTTP endpoints" is gone (the Endpoints intro now gives groups, no count). Item A drops from two sites to one on this page (`:30` purpose wording gone). Three section-anchor Sources lines (`[Components]()`, `[Dependencies]()`, `[Endpoints]()`) are gone: the model wrote raw labels this time and the label check took them; Purpose was then left with no cite and the repair pass wrote `:32` (Y13 item 5 path). The dangling "The page refers to that table …" and "… rather than redrawing them." are gone. V "`multi_workspace_enabled` … cursor helpers", "Goal reads in the web UI go through `getGoal`" are gone; the "three places" W above is the new form of the over-narrow reads claim.

Broken text: none of the slice12 classes. `:45-47` three blank lines before the diagram (where meta #18 stood). Sources-line placement: in the pre-check every Endpoints Sources line stood one paragraph above the paragraph it cites (the model's off-by-one: the auth-route cites under the intro, the session cites under the auth paragraph, …); the final page has each line under its own paragraph (`:111`, `:115`, `:119`, `:123`, `:127`, `:131`), which matches the cited routes. #25: the access table's Sources line (11 `routes.py` guard lines) moved down past two paragraphs and merged into the `update_task` filtering paragraph's line `:240` (misaligned; nothing lost, the table has its own Source column).

### component--core-auth.md (n 138: C 131 / W 0 / V 7)

Removals: 2 meta (#26 "This page covers the component's behavior … rather than repeating them.", the tail of the placement paragraph; #27 "The file exports no key symbols of its own."; both right, sentence-level), 1 sources-merge (#28, two stacked lines under the CSRF-key paragraph folded into one `:132`; stays under its own paragraph). No trigger, guard or verb fire on this page (slice12 #23-#25 shapes do not arise: the `_account_session` sentences carry no "on each request", and the `_google_link_branch` paragraph is true). No tail cut.

W: none.

V: `:89` "The table lists each route with its handler." and `:152` both intro sentences ("The table below summarises the main write paths. Reads used only for lookups or locking are omitted."); `:159` row "`auth_session` | Updates `csrf_hash`" (only when the CSRF cookie is not current, `routes.py:1166-1181`; slice11/12 V); `:169` "Finalization removes the auth data and the owner row" and diagram node `:178` "finalize_account_erasure: delete auth rows, GoogleIdentity, Owner" (account 1 is kept as a tombstone, `deletion_worker.py:42-49`; the bullet `:47` states it; slice9-12 V); `:214` "In those cases it rolls back and returns `None`." (the malformed-owner-id case returns `None` without a rollback, docstring "rolled back, except for a malformed owner id which has no open locks", `routes.py:937-944`).

Checked and correct (examples): purpose and placement (5 deletion files); 8 bullets (throttle and backoff; Argon2 `verify_password`/`verify_login_password` with the dummy hash "reduces the obvious missing-email timing oracle" `service.py:14-32`; `_google_userinfo_valid` issuer/subject/verified email `routes.py:1018-1028`; five-minute reauthentication; `_lock_owner_session`, `_account_session`; receipt cookie and `receipt_operation`; `authorize_account_erasure` "Require durable original scope and disabled identity" `deletion_service.py:15-39`; advisory lock, phases, account-1 tombstone); key-file paragraphs (`erase_auxiliary_data` checkpoint page then Redis SCAN, "Only numeric SCAN progress and a checkpoint-completed marker" `deletion_auxiliary.py:54-66`; auth model constraints; `recover_bootstrap_account_in_uow` "Host-only recovery of the sanitized bootstrap tombstone", `ValueError` refusals `recovery.py:1-81`; deletion model; `google_schemas.py` start/status/reauthenticate classes; `_table_owner`; `recover_account_deletions` docstring "At most four stages run per sweep. Failures retain status and original authority; terminal records alone expire after seven days" `deletion_worker.py:166-171`; `authenticated_session_ref` and `lock_access_fence(auth_sessions=(ref,))` `public.py:183-189`; `__init__.py`); "exposes 18 HTTP endpoints" (15 `@router` in `routes.py` + 3 in `deletion_routes.py` = 18, exactly the table); 18 rows; dependency paragraph; write chain and 6 diagram edges (`require_owner_write` → `_authorize_owner_write` → `_origin_allowed`, `require_owner`, `_valid_csrf` → `_csrf_signature` → `derive_key`, `dependencies.py:189-218`); CSRF key paragraph (`csrf_signing_secret`, `"csrf-hmac"`, 503, `X-CSRF-Token`); `_current_session` (docstring "Nonbootstrap identities always fail here, including when the rollout flag is enabled. Account-scoped endpoints must deliberately select require_account instead." `:96-105`); data paragraphs (four entities; columns and defaults `account_state` `"active"` `models.py:54-55`, `status`/`phase` `"queued"`, `cursor`, `error_code`, `next_attempt_at` `deletion_models.py:31-46`; bootstrap and invited provisioning incl. the invited `GoogleIdentity` `public.py:352-405`); 9 of 10 write rows (`change_password` replaces the hash, deletes sessions, adds a new one `routes.py:676-688`; `_google_link_branch` creates or updates the identity and sets `email_verified_at` only when `owner.email == email` `:979-988`; `accept_account_deletion` creates the operation, disables the owner, deletes sessions `deletion_routes.py:117-128`); deletion paragraph (16 tables per call, `cursor["table"]`) and 4 of 5 diagram edges; bootstrap recovery updates `Owner` in place; all error paragraphs (`_allow_attempt` 5/20; `_valid_csrf` early returns; `_current_session` not instance operator; `_account_session` missing/idle; `accept_account_deletion` blockers, receipt token `None` → 409, password → 400, existing receipt → 409 `deletion_routes.py:100-116`; worker raises; `_consume_google_state` 503 and 2 s; `_google_link_branch` five `None` cases and `_require_recent_reauthentication` `routes.py:942-974`; `normalize_account_email` 320, one `@`, whitespace, local part 64 `public.py:22-38`).

Fixed vs slice12: W item A is gone from this page (slice12 `:34` "Its internal state, such as session persistence, stays private"; the placement paragraph now says "a core layer that feature modules build on"). The dangling "It also requires recent password reauthentication …" (slice12 `:170`) is gone: the `_google_link_branch` paragraph is whole and true, with its five `None` conditions (the content slice12 lost with #25). The `_account_session` facts lost by slice12 false removals #23, #24 are on the page (`:44`, row `:158` "only when the previous touch is older than the touch interval"). V "`auth_session` lists sessions" (bullet) is gone. Misaligned `deletion_auxiliary.py:1-109` cites on purpose/placement are gone (`:32` now cites `routes.py`, `google.py`, `deletion_worker.py`).

Broken text: none.

### component--modules-tasks.md (n 122: C 111 / W 1 / V 10)

Removals: 1 verb (#63, **false**, see Task 3), 1 sources-merge (#64, two stacked lines at the page end folded into one `:165`; both were already under the `_call` paragraph, no move). No duplicate, dangling or tail cut (slice12 had a cut last Sources line here).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :24 | "It is one feature module among several, each owning its services, REST routes, agent tools, and registration metadata." | Same item as overview `:38` (new item E2 below): only `automations`, `goals`, `tasks` of the 23 `modules/*` packages have agent tools; `knowledge` has no routes or descriptor; `export`, `model_gateway` have no service `public.py`. Second site. |

V: `:21` "… which exposes the module-level functions `list_tasks`, … `delete_task` through `TaskService`", `:29` "… services through `TaskService` and the module-level functions …" and `:45` "The `TaskService` wrapper exposes these operations to callers." (`TaskService` `public.py:997` has no caller anywhere in the clone; routes `tasks/routes.py:109-188` and tools call the module functions; the slice11/12 item C shape on the tasks side, without the "only" that made it W on goals); `:24` "The tasks module sits in the repository's modular layered architecture." (unsupported label); `:54` "Seed scope checks and ID derivation are defined in the early part of the same file." (line talk); `:81` "Other modules call the tasks module through `detach_goal_tasks`" (goals also calls `create_task_in_uow`, `linked_task_completion`, `accepted_task_results`, `validate_linked_tasks`, and automations calls `list_due_within`; over-narrow); `:91` "The model declares association relations to the owner, goals, and workspaces." (foreign keys only; slice7-12); `:135` guard-table intro; `:155` "Two checks in `validate_export_fences` exit by returning rather than raising." (four checks return: owner, snapshot count, timestamps, digest, `public.py:227-262`; the next sentence lists three); `:163` "`_call` re-raises `TaskMissing`, `TaskConflict`, and `ValueError` …" (it converts them to HTTP 404/409/422; slice10-12 V wording).

Checked and correct (examples): purpose sentences 1-3; coordination with goals (lock goals first, reconcile, `create_task_in_uow` for accepted plans); 7 of 8 bullets (routes and `_call`; tools `tasks.list`, `.create`, `.update`, `.complete`, `.delete` `tools.py:169-224`; soft delete keeps `status`/`completed_at` "as lifecycle history" `public.py:829-831`; due-field exclusivity, 100 unique `entity_ids`, aware instants, "task patch must contain at least one mutation field" `schemas.py:46-81`; export fences; `ensure_demo_tasks`); key files (`list_due_within` used by `modules/automations/producers.py:289`; `_current_entity_projection`; seed; erasure; `__init__.py`); 5 routes; events declared only (`task.created` etc. appear only in `descriptor.py:25`); `detach_goal_tasks` behaviour; `_admit` "task workspace", `admin_read_only_on_lock=True` (`:101-113`); columns and defaults; web `Task` type; schemas; `create_task` order; `validate_entity_references_for_write`; revision increment and `_task_goal_locator`; soft delete and "Every read path filters on `deleted_at IS NULL`" (`get_task`, `list_tasks`, locator, `_task_export_scope` `:132-139`, `accepted_task_results`, `linked_task_completion`; `validate_linked_tasks` reads tombstones only to reject them); `list_tasks`/export reads; seed `revision=1`; tools reuse the service; schema bounds (title 1-500, description 10,000 `schemas.py:18-19`); `TaskUpdate` null rules; `TaskExportFence`/`TaskExportPage`; all 7 guard rows (`update_task` `:599-629`: missing, title cleared, `completed_at` only for `done`, both due fields); `_require_update_revision` (link moved or stale → `stale_revision`, `MAX_REVISION` → `revision_exhausted` `:548-566`); bulk bounds; `export_page` raises on bad owner/kind/limit and `NotFoundError` for an unknown owner (`:152-155`); `_admit_seed` `TypeError`/`ForbiddenError`/bool flag (`seed.py:21-26`); `TaskFilter` `ValidationError`.

Fixed vs slice12: the three dangling sites are gone (`:23` "this facade": no duplicate removal this run; `:116` "It first calls `_admit`": the `detach_goal_tasks` paragraph `:81` is whole with its subject). The V "`public.py` also holds the goal-reconciliation and detach logic", "The export path is the most involved part", "Goal-link lists are bounded" are gone. The last paragraph has a Sources line (slice12 tail cut). The `create_task_in_uow` reconciliation W was not written in its wrong form: the model split it into "`create_task_in_uow` handles task creation, and the update path reconciles …", which is true, and the verb check removed it (#63).

Broken text: none.

### component--modules-goals.md (n 109: C 100 / W 2 / V 7)

Removals: 1 meta (#29 "It exposes no key symbols.", right), 1 duplicate (#30, the descriptor sentence appended to the placement paragraph, twin `:42`, right), 1 dangling (#31 "It also creates the module-level descriptor instance …", right: chained after #30, twin `:42` sentence 2), 31 sources-merge (#32-#62; stacked one-cite lines folded; three moves, see broken text). Tail cut 1: the last paragraph's second sentence ("It raises `TypeError` when the scope is not a `WorkspaceContext` or `InternalJobScope`, and raises `ForbiddenError` when a workspace scope's role is not `owner"); `:157` keeps the first sentence, with no Sources line.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :24 | "Each feature module owns its services, REST routes, agent tools, and registration metadata, while the web UI consumes …" | Item E2 (third site; overview `:38`, modules-tasks `:24`): 20 of 23 `modules/*` packages have no agent tools. |
| :79 | "Changes to goal rows happen only through the `GoalService` facade in `modules/goals/public.py`, which wraps an async SQLAlchemy session." | Item C (slice11 item 3, slice12 C; carry-over): `GoalService` (`public.py:1126`) has no caller in the clone; routes call the module functions through `_call` and tools call them directly, which the page says at `:91`. |

V: `:21` "… idempotent acceptance of AI-proposed plans …" and `:34` "Accepts AI-proposed plans idempotently …" (AI unverified, 2 sites); `:24` "… follows the repository's modular layered architecture." (label); `:27` sentences 2-3 (navigation); `:75` "The model has no relations to other tables." (no `relationship()`, but `ForeignKey("owner.id")` and two `ForeignKeyConstraint`s, `models.py:72-90`; slice11/12 V); `:79` "Most writes are row-level operations:" (list intro). Diagram node `:97` "public GoalService functions" carries item C's wording (edges themselves right).

Checked and correct (examples): purpose sentences 1 and 3 (routes, tools, seed, erasure declarations); 6 of 7 bullets (`stale_revision`/`revision_exhausted`; `reconcile_task_milestone` "bounded to two goals" `public.py:496-497`; export fences; routes; the five tools; `AccountErasureOwner` "must validate the persisted deletion operation first"); descriptor and `__init__.py`; `lock_owned_goal_links` (two distinct IDs, `workspace_id` filter, `order_by(Goal.id)`, `with_for_update()`, missing or foreign → `ValueError`, `:424-450`); `GoalRead.references_fit_goal_bound` (`schemas.py:131-135`); 6 routes; `_admit` ("goal workspace", admin read-only on lock); model facts (`uuid7`, `progress` `0.0`, `manual_progress` `false`, `revision` `1`, JSONB lists, `func.now()` `models.py:88-111`); the five write bullets incl. `accept_plan` `goal.milestones = milestone_values` (`:1089`) and `reconcile_task_milestone` (`:535-536`); reads; tools delegate; export; seed (docstring "a durable coordinator receipt prevents this function from running again after hard deletion. This function flushes but never commits so the linked tasks and completion receipt remain one transaction." `seed.py:110-116`); schema bounds (`GoalCreate.unique_milestones`, `references_fit_goal_bound` `:45-58`; `patch_has_mutation` incl. `manual_progress` `:79-97`; `GoalUpdate.unique_milestones` `:102-106`; `PlanProposal` validators `:178-207`); `create_goal` guards; lookup/locking guards; revision guards (`delete_goal` stale/exhausted `:809-820`); plan guards (`_require_plan_acceptable` active/stale/exhausted/1000 `:1016-1033`; `_check_plan_bounds` 1000, 100 references, `task_index`, duplicate proposal milestone IDs `:905-937`); export guards in both modules; `_admit_seed` first sentence.

Fixed vs slice12: W item B ("`public.py` holds the REST routes … erasure and seed metadata", 3 sites) is gone: `:21` gives routes, tools, seed and erasure to the module, `:27` puts erasure in `erasure.py`, and the "The file also contains …" list is not written. W (G) "These are the only direct write paths" is gone: the write list now includes `accept_plan` and `reconcile_task_milestone`. Item C stays (one site, as slice12). V "duplicate or unresolved milestone IDs" is now "duplicate milestone IDs" (C). V "centred on `GoalService`" is gone.

Broken text: `:157` the `_admit_seed` paragraph ends after its first sentence with no Sources line (tail cut). Sources-line moves by the merge (Task 4 item 3): the three write-bullet cites `public.py:564-581`, `:716-722`, `:829` (pre-check: stacked under the reads paragraph) were placed under the next paragraph, the tools paragraph `:93` (misaligned: the tools' own cites sit under the diagram `:103`); the `GoalCreate` validators paragraph `:127` lost its line `schemas.py:48-58`, which moved down into the `GoalUpdate` paragraph's line `:131`; `schemas.py:130-138` moved from the export paragraph down to the input-validation paragraph `:115` (better aligned there).

### component--apps-web-modules-account.md (n 55: C 48 / W 2 / V 5)

Removals: 3 meta (#65 "This page covers the module's responsibilities, …", #66, #67 "The file defines no key symbols." ×2; right), 2 guard (#68 the clause "The guard's exit is a plain `return`" of "… , so the action stops without throwing or showing an error.", right as a clause but the kept half is still W; #69 "`createReloadActions.retryLoad` uses the same `!latest` check and the same plain `return` exit, so a stale load attempt is dropped silently.", right, W), 6 sources-merge (#70-#75; the bullet's four stacked lines `:48`; the two `!latest` lines folded into `:94` after #69 took the `retryLoad` paragraph; the two `min_length` lines `:114`; all stay under their own or the surviving paragraph).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :90, :92 | ":90 The reload guards exit quietly and do not raise an error." / ":92 The action stops without throwing or showing an error." | Item D (slice11 item 8, slice12 D; carry-over, eighth wording): under `!latest` both `discardAndReload` and `retryLoad` call `setReloadError(true)` before `return` (`preferences-dialog.tsx:641-644`, `:664-667`), so the user is shown the reload error. The guard rule (#68) removed the clause "The guard's exit is a plain `return`" and kept "so the action stops without throwing or showing an error" as a new sentence; the intro sentence `:90` was not judged (no code span). Two sites. |

V: `:27` "… the web UI counterpart of the account features in the modular layered architecture" (label), "The deletion screen, `AccountDeletionIntro`, also calls `/api/v1/exports/json`." and `:66` "`AccountDeletionIntro` … sends a GET request to `/api/v1/exports/json`." (a download link, `account-deletion.tsx:42-53`; slice8-12 V), `:27` navigation sentence; `:112` "The same minimum is enforced at two checks in the hook." (line talk; slice12 V).

Checked and correct (examples): purpose (path `apps/web/src/modules/account`; the six areas; `PreferencesDialog`); placement sentences 2-3; 6 bullets; `deletion-api.ts` (receipt fallback on ambiguous or failed submit); `skin-picker.css`; `index.ts` seven re-exports and the comment "the only surface other modules should import from"; POST/PUT sentences (`deletion-api.ts:32-40`, `change-password-dialog.tsx:39`, `preferences-dialog.tsx:404-410`); the three Google-link state paragraphs (`google-link.tsx:53-97`); error intro sentence 1; `discardAndReload` returns early on `!latest`; `readAccountDeletionStatus` throws `ApiError` when `!response.ok` (`deletion-api.ts:19`); status alert, 404 `noReceipt`, retry hidden after `succeeded`; `DELETE` confirmation; 128-char password; 12-char rule (`tooShort: next.length > 0 && next.length < 12` `change-password-dialog.tsx:71`); `password.mismatch`; `display_name` 80.

Fixed vs slice12: the slice12 wording of item D ("no error is raised or shown … simply skipped") is gone, and the `retryLoad` sentence went (#69); but the claim survives in two shorter sentences (above). The page title is "Web Account Module" (slice12 "Web Account Feature (apps/web/modules/account)"); the prose path is right. The count W (four endpoints) was not written. "The main logic sits in lines 17-21 and 27-74." is gone. The Interfaces section no longer opens with a blank line.

Broken text: none (the kept half of #68 reads cleanly; it is wrong, not broken).

### component--apps-web-modules-goals.md (n 60: C 56 / W 0 / V 4)

Removals: 1 meta (#76 "The context records six outbound HTTP calls and no endpoints exposed by this component.", right, sentence-level; no tail). No verb removal (slice12 #41 shape: the add-milestone guard sentence is on the page and kept, `:107`). `retried_repetition`. No tail cut.

W: none.

V: `:23` "… review and accept AI-proposed goal plans", `:45` "Reviews AI-proposed plans …", `:115` "AI-proposed plans are validated in `proposal-review.tsx` before acceptance." (AI unverified, 3 sites); `:89` "The records for these calls do not name a calling symbol, so the form is recorded as a direct caller of the client API." (context meta).

Checked and correct (examples): purpose and placement (path `apps/web/src/modules/goals`; barrel exposure); 6 of 7 bullets (filters and ID lists; `GoalDetail` read/edit and admin-hidden delete; `GoalForm` `expected_revision`; `deleteGoal` revision as query parameter `api.ts:67-75`; proposal revision check and `acceptPlan`; CSRF headers on the four writes; 10-cell ASCII bar); `index.ts`; `goal-skin.css`; HTTP-only-through-`api.ts` and 6 rows; data paragraphs (`getGoal` at `proposal-review.tsx:358`, `:371`, `goal-detail.tsx:289`, `:328`; `useGoalWriteMutations`; "The goal form is the only place that creates goals" (`createGoal` is called only at `goal-form.tsx:287`); `CurrentGoalReview` docstring "adopts its revision for the next write"; `types.ts`, `public-api.ts`); error paragraphs (title 500; milestone 500/100, add disabled when blank or full and `addMilestone` 100 cap `goal-form.tsx:55`, `:85`, `:87`, `:392`; progress 0-100; `proposalDeadlinesAreValid` and its regex `/(Z|[+-]\d{2}:\d{2})$/i` `proposal-review.tsx:303-308` and both rows; `AcceptError`; refresh helpers; `GoalReadStatus`).

Fixed vs slice12: false removal #41 does not recur (the add-milestone guard is kept, Y13 item 3b). The clause-meta tails "None are listed here." and "It lists no endpoints …" are gone (no clause-level meta this run on this page). V "The component reads goal data through `getGoal`" and "Writes go through three functions" are gone; "`useGoalWriteMutations` … hides the delete dialog" is now on `GoalDetail` (C). AI-proposed: 3 sites (slice12 4). Page title "Web Goals Module" (no wrong path).

Broken text: none.

### component--apps-web-modules-tasks.md (n 60: C 52 / W 1 / V 7)

Removals: 1 meta (#77 "This page covers the web-side UI and client logic only.", right, sentence-level), 1 identifier (#78 "The guard's outcome is `return_error`, so it stops submission and reports the problem rather than sending the request.", right, W: no `return_error`, the guard is a bare `return`, `task-form.tsx:284-289`; same as slice12 #54). No sources-merge, no tail cut.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :92 | "… changes reach the server through the client API functions that this entry point exposes." (about `public-api.ts`) | `public-api.ts:3-4` re-exports only `fetchTasks`, `getTask` and three types; the write functions `createTask`, `updateTask`, `deleteTask` are not exposed there (they are used inside the module). New site of the slice9-12 V "re-exports the API client functions", now stated about writes, which makes it false. New item J. |

V: `:26` navigation; `:78` "The available context does not list any events, other modules this component calls, or endpoints it exposes …, so those dependencies are not described here." (context meta; the meta check did not take it: "The available context" with "does not list" is not in its pattern list); `:84` "The type declares no relations." (a TypeScript type; filler); `:88` "The model declares associations to `owner`, `goals`, and `workspaces`." (foreign keys only; slice7-12); `:92` "It re-exports the API client functions and task types …" (two of the six functions; slice9-12 V); `:98` "… returns early with an error when any of four conditions holds" (the four conditions are right, but the guard is a bare `return` with no error; "with an error" is the `return_error` context label leaking into prose after #78 took its sentence); `:102` table intro.

Checked and correct (examples): purpose (path `apps/web/src/modules/tasks/`); view selector and keyword filters; 7 bullets (finished tasks sink in a sorted copy `task-list.tsx:176-177`; `useTaskToggle` 409 reload; detail components and admin read-only; `TaskForm` title and offset; delete dialog and revision conflict; six wrappers incl. `fetchTasksByIds`); `index.ts` ("the only surface other modules should import from"); `fetchTasks`; five endpoints and 5 rows; web `Task` fields and nullability (`types.ts:9-23`); server model extras and defaults (`uuid7`, `inbox`, `[]`, `1`, `func.now()` `models.py:85-105`); `public-api.ts` "without loading the React component graph" (`:1-2`); the 6-row validation table incl. `TaskFields` `dueAt` pattern (`task-form.tsx:54`, `:58`, `:108`, `:287`); `refreshCurrentTask` ×2; `TaskReadStatus`; `TaskDeleteError`.

Fixed vs slice12: the meta tail "This section covers only the entry point and `fetchTasks`." and the three blank lines are gone. "Status toggling and the other listing and editing actions … go through these same operations" is gone. The `TaskFields` `dueAt` row (slice11 false removal #72) is kept again. Page title "Web Tasks Module" (no wrong path).

Broken text: none.

### key_flows.md (n 142: C 123 / W 0 / V 19)

Removals: 3 label (#79 the Purpose line `[C1]() [C2]() [C6]()`, right; #80 the section-anchor line "Sources: [Entry Points](), [Main Flows](), [Error Handling](), [State Changes]()" under the page-organization paragraph, right; #81 "Sources: [State Changes]()" under the reading-guide paragraph, right), 1 guard (#82, **false**, see Task 3), 1 stored (#83 "Goal progress is derived from milestones rather than entered directly.", right, W: `manual_progress` lets an owner enter progress, `goals/models.py:97`, `public.py:534`), 1 sources-merge (#84, see broken text). The Purpose section got a repair-written Sources line `:36` (five whole-file cites) after #79. No tail cut (slice12 had one).

W: none.

V: `:34` "This page summarizes the main end-to-end behaviors …" (page meta) and "… review and accept AI-proposed goal plans" (AI unverified); `:38` five page-organization sentences ("Each section answers a different question." and the Entry Points / Main Flows / Error Handling / State Changes descriptions; slice12 had the same five); `:40` "Read the page as a description of the behavior shown in the source context.", "Where a docstring and the code differ, this page follows the code." and the navigation sentence (page meta; the example sentence between them is C); `:48` both table-intro sentences; `:74` "`finalize_account_erasure` removes the remaining sessions, Google identities, and owner record" (account-1 tombstone, `deletion_worker.py:42-49`; slice9-12 V); `:129` "It locks at most two goals" (`reconcile_task_milestone` takes already-locked goal IDs and raises above two, `public.py:487-498`; it locks nothing itself); `:139` "`_login_verify` reads the `Owner` by email (`session.scalar`, with an `session.execute` fallback)" (inverted: the email lookup is `session.execute` `routes.py:365-367`; `session.scalar` reads account 1's hash when no identifier is given `:352-355`; the slice11 V is back); `:159` "… and deletes the session cookie (`await session.delete(auth)`)" (it deletes the `AuthSession` row, `routes.py:990`; no cookie is touched there); `:163` table intro; `:224` "Progress is reported through `deletion_status`, which reads unexpired deletion receipts …" (`deletion_status` is a pure projection; `receipt_operation` does the unexpired lookup, `deletion_service.py:42-56`; slice11 V back) and the diagram edge `Cleanup writes --> Unexpired deletion receipt` (`:231`).

Checked and correct (examples): purpose sentences 3-4; entry paragraph, 11 rows, auth/deletion entry sentences; web entry components (`AcceptPlanButton` and `ConfirmAcceptDialog` `proposal-review.tsx:160`, `:312`, `:419`; `useGoogleLinkController` `google-link.tsx:18`); recovery sweep (four operations, advisory lock) and 5 diagram edges; goal detail/form/service flows; `accept_plan` milestone replace; `list_deadlines_within`; task create/update/delete statements (`session.scalar` existence check `:416-421`, `revision += 1`, soft delete by assignment); `_task_goal_locator`; both tool mappings; `reconcile_task_milestone` sentences 1, 3, 4; `lock_account_admission` (`public.py:207-263`); `_account_session` "only when more time than `_LAST_SEEN_TOUCH_SECONDS` has passed" (`dependencies.py:131-133`; the slice12 #23/#24 trigger shape, kept this time); `auth_session` `row.csrf_hash` "when it issues a CSRF token"; logout; reauthenticate; `change_password`; Google sentences 1-4 and 6 (identity read by issuer/subject, add when absent, `email_verified_at` only on equal emails, `identity.email` update, unlink); all 6 guard rows (`Reauthentication required` 403 incl. negative age `routes.py:425-430`; 503; `55P03` → 409 "Authentication state changed; retry the request"; `_lock_auth_session` missing/foreign/expired → 401 `:475-493`; tasks `_call` 404 `task_not_found` / 409 / 422 `invalid_task_request` `tasks/routes.py:39-60`); session, reauthentication, lock paragraphs; goal revision fences and `delete_goal` re-raising `TaskConflict` as `GoalConflict` (`public.py:827-828`); task guards incl. the `GoalConflict` → `TaskConflict` rollback; entity-reference check incl. `update_goal` (`public.py:692-696`); erasure authorization; `GoalMissing` UI path; `_calculate_progress` (1 of 4 → 25.0; docstring "including task links" `:296`); `_lock_goal` "first domain lock" (`:383-402`); task facade paragraph ("Create and update reconcile the linked goal and validate entity and goal references before writing": `create_task` and `update_task` both reconcile, `:466-475`, `:641-650`); approval-gated goal tools; deletion gate and 4 of 5 edges; auth fail-closed paragraph; `_call` and idempotent acceptance.

Fixed vs slice12: W (H) "`create_task_in_uow` and the update path reconcile …" is gone; the claim is now told without the wrong name (`:216`, C). The goal-progress carry-over was written a third way ("derived from milestones rather than entered directly") and removed by the stored rule (#83). V `_google_link_branch` "reads the `GoogleIdentity` for the email" and "cursors … with validated fences" are gone. No raw labels and no section-anchor cites reach the page (#79-#81). Page meta grew: 5 page-organization + 3 reading-guide sentences (slice12 5 + 1).

Broken text: the Google sign-in paragraph `:159` has no Sources line (same in the pre-check; no check flags an uncited paragraph inside a cited section). Sources-line move (#84; Task 4 item 3): the guard table's line (`dependencies.py:109-146`, `:54-60`, `routes.py:425-430`, `:433-441`, `:475-493`, `tasks/routes.py:39-60`) moved down past the session-guard and reauthentication paragraphs and merged into the lock-contention paragraph's line `:184`; the table has no Sources line and the lock paragraph now carries the session, CSRF, reauthentication and tasks `_call` cites (misaligned).


### configuration.md (n 28: C 23 / W 0 / V 5)

Removals: 12 meta (#85-#96) and 1 label (#97 the `[Configuration Values]()` context cite), all right. #88 ("no such list appears in the provided context.") and #89 ("Build and Deployment and Environments are also unsupported: …") were clause-level and left tails (see broken text). #91 mixes a minor true clause ("read from the settings object at call time") with context meta; counted right, the sentence is anchored on the meta. Tail cut "Sources: none in context", right. Run report `no_citation_section:Build and Deployment` is expected (the section is meta only). The repair pass wrote the Purpose Sources line `:34` (`core/auth/dependencies.py:1-218`, `core/auth/service.py:1-32`), kept in the page.

W: none.

V: `:32` three sentences: "The supplied material is limited.", "The Configuration Values section states that it lists …" (left after clause meta #88) and "Those sections cannot be documented from this material." (dangling, left after #89); `:67` two repair-written meta sentences ("Not covered by the indexed sources." and "None of the available sources …").

Checked and correct (examples): all 18 table rows (`MAX_REVISION`, descriptor `enabled` True, `erasure_order` 60, tasks `id`/`version`, session/CSRF/throttle constants and the deletion receipt TTL, each against its cited line); `:61` 3 sentences; `:71` 2 sentences.

Broken text: the dangling tail `:32` "Those sections …" (antecedent removed by #89).

### Index pages (n 10: C 7 / W 0 / V 3)

- `index--overview` (1): "… web UI, REST API, AI agent tools, and resumable account deletion." C.
- `index--architecture` (1): "feature modules with services, REST routes, agent tools, and registration metadata". Scored C: unlike E2 it does not say "each module", and the two documented feature modules (goals, tasks) have all four. Close to E2; would be W if read as all 23 modules.
- `index--components` (6): core-auth C; goals C (export snapshots, demo seed data, registration verified); tasks "… demo seeding, messaging, and module registration" V (events are declared in the descriptor only, nothing sends or consumes them; slice12 same); web account C; web goals "reviewing and accepting AI-proposed goal plans" V (the AI producer is not in the indexed sources; slice12 same); web tasks C.
- `index--flows` (1): "… scheduled jobs, and messaging across goals, tasks, auth, and account deletion" V (same messaging point).
- `index--operations` (1): C.

Titles: "Web Account/Goals/Tasks Module"; no `apps/web/modules` string on any index or page (Y13 item 6).

## Totals

| Run | n | C | W | V |
|---|---|---|---|---|
| slice10 | 958 | 90.6 % | 0.8 % | 8.6 % |
| slice11 | 932 | 90.3 % | 1.7 % | 7.9 % |
| slice12 | 965 | 90.2 % | 1.3 % | 8.5 % |
| **slice13** | **984** | **89.8 % (884)** | **0.91 % (9)** | **9.2 % (91)** |

Per page (n C/W/V): overview 93 83/1/9; architecture 167 150/2/15; core-auth 138 131/0/7; modules-tasks 122 111/1/10; modules-goals 109 100/2/7; web account 55 48/2/5; web goals 60 56/0/4; web tasks 60 52/1/7; key_flows 142 123/0/19; configuration 28 23/0/5; index 10 7/0/3.

W sites (9):

| Item | Sites | Page:line | Kind |
|---|---|---|---|
| A auth session persistence called "private" | 1 | architecture `:179` | carry-over |
| C goals reached "only through the `GoalService` facade" | 1 | modules-goals `:79` | carry-over |
| D `!latest` guard "exits quietly" / "stops without throwing or showing an error" (the block calls `setReloadError(true)` before `return`) | 2 | web account `:90`, `:92` | carry-over, new wording |
| E2 "each module owns … agent tools" (3 of 23 modules have tools) | 3 | overview `:38`, modules-tasks `:24`, modules-goals `:24` | slice12 E reworded |
| I "Goal data is read in three places" (count from a generated table; the page and source show more readers) | 1 | architecture `:198` | new |
| J writes "reach the server through the client API functions that this entry point exposes" (`public-api.ts` exports only `fetchTasks`, `getTask`, types) | 1 | web tasks `:92` | new |

Reading: W is under 1 % for the first time since slice10, and 5 of the 9 sites (A, C, E2) are model generalizations that need whole-repo facts. C is 0.4 pt lower than slice12 and V 0.7 pt higher; the V growth is page-organization meta on key_flows (8 sentences) and the configuration meta that survived as tails or repair text.

## Task 2: slice11 W items

| # | slice11 item | slice13 status |
|---|---|---|
| 1 | wrong path `apps/web/modules` (prose in slice11, titles and index labels in slice12) | fixed: 0 hits; titles and index labels use the real directory |
| 2 | A auth persistence "private" | still: 1 site (architecture `:179`; slice12 had 4) |
| 3 | C `GoalService` facade routing | still: 1 site (modules-goals `:79`, "only through the `GoalService` facade") |
| 4 | B `public.py` "holds the routes" | fixed (slice12 had 3 sites; now 0) |
| 5 | `_google_link_branch` "owner cannot be locked" | fixed: the Google paragraph is now true (identity read by issuer/subject, key_flows `:159`) |
| 6 | `_task_goal_locator` "no matching goal" | fixed (still "no matching task", C) |
| 7 | `AccountDeletionIntro` "to load the deletion preview" | V (as slice8-12) |
| 8 | D `!latest` guard "does not raise an error … simply stops" | still: 2 sites, new wording (web account `:90`, `:92`) |
| 9 | goal progress "calculated … rather than entered" | removed rightly: written a third way ("derived from milestones rather than entered directly") and taken by the stored check (#83) |
| 10 | "three top-level areas" | fixed; the layout is told per folder, but E2 sits on the same page (overview `:38`) |

Counts (10 items): fixed 5 (1, 4, 5, 6, 10), removed rightly 1 (9), vague 1 (7), still wrong 3 (2, 3, 8). None removed wrongly.

slice12-new items: E reworded as E2 (3 sites); F fixed; G fixed; H fixed (the reconcile claim is told without the wrong name, key_flows `:216`, C).

## Task 3: removed units

97 removed units (slice12 83, slice11 88): 41 sources-merge, 30 meta, 12 label, 5 duplicate, 3 guard, 2 identifier, 1 verb, 1 stored, 1 dangling, 1 `sources` (empty dot line #3).

| # | Page | Check | Verdict |
|---|---|---|---|
| 1-2, 12-17, 79-81, 97 | overview, architecture, key_flows, configuration | label | right (raw `[Cn]`/`[En]` labels and context-anchor cites) |
| 3 | overview | sources | right (empty dot line) |
| 4-11 | overview | meta | right (context meta) |
| 18-19 | architecture | meta | right |
| 20-23 | architecture | duplicate | right (true duplicates of earlier sentences) |
| 24 | architecture | identifier | right (`http_endpoints` meta sentence) |
| 25, 28, 32-62, 64, 70-75, 84 | several | sources-merge | right as merges; #25, #84 and two modules-goals groups landed on the wrong paragraph (Task 4 item 3) |
| 26-27, 29 | core-auth, modules-goals | meta | right |
| 30 | modules-goals | duplicate | right |
| 31 | modules-goals | dangling | right |
| **63** | modules-tasks | verb | **false** |
| 65-67, 76-77 | web account, web goals, web tasks | meta | right |
| 68-69 | web account | guard | right (#68 removed a clause only and left the W D sentence) |
| 78 | web tasks | identifier | right (no `return_error`) |
| **82** | key_flows | guard | **false** |
| 83 | key_flows | stored | right (`manual_progress` exists, `goals/models.py:97`) |
| 85-96 | configuration | meta | right (#88, #89 clause-level, left tails; #91 borderline) |

**False removals: 2 of 97** (2 of 56 non-merge). slice12 7/83, slice11 3/88.

- #63 (verb): "`create_task_in_uow` handles task creation, and the update path reconciles goal links and validates entity and goal references." Both halves true (`update_task` calls `reconcile_task_milestone`, `require_active_goal_link`, `validate_entity_references_for_write`). The check bound the first code span as subject of the second clause's verbs. Lost: the update-path reconcile/validate statement on modules-tasks (key_flows `:216` still says it, so the wiki keeps the fact once).
- #82 (guard, Y9-3 "returns `None`" pattern): "`get_active_account` itself returns `None` for disabled or incomplete accounts, and for any account other than account 1 when `multi_workspace_enabled` is off." True (`core/auth/public.py:57-80`): the exit really is `return None`. Lost from key_flows; no other page states the multi-workspace rule.

Slice12 shapes: #6-#8 (diagram containment) do not arise (no layout diagram written); #23/#24 (trigger) do not recur (key_flows "only when" sentence kept); #41 (inline comparison) does not recur (web goals `:107` kept); #29 (verb subject) recurs as variant #63.

Truncated tails (4, all right or harmless): architecture config table cut to 2 rows; modules-goals `_admit_seed` second sentence; configuration "Sources: none in context"; overview task table at the PATCH row.

Citation file (`slice13-design_citations.json`): 906 cites, file_exists 1.0, range_valid 1.0, with range 85.2 %, names_supported 86.9 % (53/61). Spot-check of the 8 problems: 7 cite lines inside the named function's body or a caller (`routes.py:651` `change_password`, `public.py:412-426` and `:680-681`, `seed.py:35`, `api.ts:13`/`:29`) and are acceptable; 1 is a wrong file: `core/auth/google.py:11-25` for `_google_userinfo_valid` (it is `routes.py:1018`; `google.py:11-25` is `google_client`).

## Task 4: Y13 live checks

- Item 1 / item 6 (real directory): 0 `apps/web/modules` hits in pages and index; titles "Web Account/Goals/Tasks Module". Pass.
- Item 2 (guard and stored rules): guard fired 3 times (#68 right but only took a clause and left W D; #69 right; #82 false, the `return None` case slice12 listed as optional). Stored fired once (#83, right). Trigger fired 0 times; the #23/#24 shape is kept. Partial pass.
- Item 3 (Sources line moves): no line moved up. Four lines moved down into a later paragraph's line: architecture #25 (access table line merged into the `update_task` filtering line `:240`); key_flows #84 (guard table line merged into the lock-contention line `:184`); modules-goals write-bullet cites `public.py:564-581/716-722/829` under the tools paragraph `:93`; modules-goals `GoalCreate` line `schemas.py:48-58` merged into the `GoalUpdate` line `:131`. Architecture Endpoints lines were realigned correctly. Fail at 4 sites.
- Item 5 (repair cites): repair-written Sources lines kept (architecture `:32`, key_flows `:36`, configuration `:34`). The final pages render them as full GitHub links, so the raw `[path](path)` form is not visible; 0 `[Heading]()` cites remain. Pass.
- Broken-text classes: raw labels 0, bare "Sources:" 0, glued names 0, section-anchor cites 0, blank-line runs 0. Remaining: dangling tails after clause-level meta, 3 sites (overview `:43` "Their folders are not described here.", `:74` "This section does not link to them.", configuration `:32` "Those sections cannot be documented from this material."), down from about 10 in slice12; uncited paragraphs in cited sections, 3 (key_flows `:159`, modules-goals `:157`, overview task table).

## Task 5: remaining W by cause

| Cause | Items (sites) | Code rule? |
|---|---|---|
| Model generalization across modules | E2 (3) | No: needs a whole-repo count of modules with `tools.py`; a prompt fact ("only goals, tasks, automations have agent tools") would help more than a check. |
| Model paraphrase of visibility/access | A (1), C (1) | Mostly no. C could take a narrow rule ("only through X" when the context shows another caller), but import-graph facts are needed. |
| Guard silence claim | D (2) | Yes: flag "quietly / without error / silently" when the guard block makes a call before `return`. |
| Count taken from a generated table | I (1) | Yes: the count check could compare "in N places" with the rows of the cited table and the readers named on the page. |
| Export surface claim | J (1) | Yes: compare "functions this entry point exposes" with the entry file's export list. |

Model paraphrase: 5 sites (A, C, E2). Rule-catchable: 4 sites (D, I, J). Without the rule-catchable sites W would be 0.51 %.

## Task 6: verdict

- W 0.91 %: under the 1 % bar. Met.
- False removals 2/97 (2.1 %): better than slice11 3/88 (3.4 %). Met.
- Broken text: one class remains, dangling tails after clause-level meta removals (3 sites); plus 4 misplaced Sources lines. Not fully met.

**Close the developer track on accuracy, with conditions.** Two of three bars are met and the third misses narrowly (3 short tail sentences, all V, no false content). Apply must-fix 1-3 below with unit tests on the cited sentences; no further developer audit is needed unless a fix changes what a check removes beyond these shapes.

Must-fix:
1. Guard check, Y9-3 "returns `None`" pattern: do not fire when the guarded exit really is `return None` (#82).
2. Verb check: do not bind a code span to the verbs of a later clause joined by ", and the …" (#63).
3. Dangling check: run after clause-level meta removals too; drop the next sentence when it opens with "Their …", "This section …", "Those sections …" whose antecedent was removed.
4. Sources-merge: when a table or paragraph loses its own line, never merge its cites into a later paragraph's line (4 sites).
5. Optional, rule-catchable W: D silence claim, I count vs table rows, J export list.

Residual W list:
- Model paraphrase: A (architecture `:179`), C (modules-goals `:79`), E2 (overview `:38`, modules-tasks `:24`, modules-goals `:24`).
- Rule-catchable: D (web account `:90`, `:92`), I (architecture `:198`), J (web tasks `:92`).
