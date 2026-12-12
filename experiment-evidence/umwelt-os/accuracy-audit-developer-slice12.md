# Accuracy audit, developer pages slice12 (design wiki, after wave Y12)

Source of truth: clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c`.
Pages: `slice12-design_pages/` (15 pages, model `claude-haiku-5-5`, engine v2, comprehensive, partial run as slice11). Pre-check text: `pre_check_pages` of `slice12-design_run_report.json` (dumped to scratch and diffed line by line against the final pages).
Method: as `accuracy-audit-developer-slice11.md`. Unit = one sentence, table row or Mermaid edge. Headings, code blocks, file lists and Sources lines are not units. C correct, W wrong (contradicted by source), V vague or unverifiable (meta, navigation, table intros, near-duplicates, broken text, "AI-proposed"). Counts by hand, about ±5 %. A wrong sentence repeated is W at each site, listed once as an item. Slice11 evidence is reused where the same claim reappears.
Audit date: 2026-12-11. Read only. No `.env` read. No page, repo or code changed. This file is the only output; written page by page.

Run facts (from `slice12-design_run_report.json`, `slice12-design_citations.json`, `slice12-design_timeline.log`): 170 s, 15/15 pages; `removed_units_total` 83 (sources-merge 32, meta 26, duplicate 4, verb 4, diagram 3, sources 3, label 2, trigger 2, guard 2, dangling 1, citation 1, count 1, identifier 1, stored 1); `rewritten_units` 1 (overview `AcceptPlanButton.onClick` → `onClick`); `truncated_tails` 4 (overview 2, modules-tasks 1, key_flows 1); issues overview `tail_cut` ×2 + `retried_repetition`, modules-tasks `tail_cut`, key_flows `tail_cut`, configuration `no_citation_section:Build and Deployment`. Citations (checker): 949, file 100 %, range 100 %, names 48/51 (3 problems); `citations_final` 802/802 grounded.

Line numbers are lines in `slice12-design_pages/<page>.md`.

## Task 1: page-by-page scoring

### overview.md (n 65: C 53 / W 1 / V 11)

Removals: 4 meta (#1-#4, right: "provided context does not include build or run commands" ×2, "does not name its framework", "does not name any external services"), 1 label (#5, right: the section-anchor Sources line `[context:Repository Layout]() …` under the page-organization paragraph), 3 diagram (#6-#8, **false**, see Task 3), 2 meta (#9, #10: the Build/Run intro; #9 right; #10 "These values control cookies, CSRF expiry, login throttling, account deletion receipts, lock waits, and export and revision limits." is a true summary sentence, scored right only as a table intro, V), 1 rewrite (`AcceptPlanButton.onClick` → `onClick`). Tail cuts 2 + `retried_repetition`: a config row cut at "| `REC" and the account-deletion paragraph cut at "… (`GET /api/v1/au".

W:
| Line | Statement | Source evidence |
|---|---|---|
| :38 | "Each package exposes a public entry point, for example `core/auth/public.py`." (about the `core` folder) | Of the 9 packages under `core/`, only `core/auth` and `core/workspaces` have `public.py`; `core/events`, `heavy_work`, `model_gateway`, `realtime`, `storage`, `system`, `tools` have none (clone listing). New. A snapshot-to-repo generalization (the slice11 overview "three top-level areas" family); no check counts or lists packages. |

V: `:30` page-organization sentence, "The configuration section covers only the constants defined in the code." (scope meta, the hedge's tail after #1 was cut out of the sentence) and the Architecture navigation sentence; `:42` "The `modules` folder holds the goal and task backend modules." (`modules/` holds 23 modules; true of the snapshot, scope-narrow as slice11 `:36` "(goals)") and "The tasks module also has REST routes in `routes.py`." (`modules/goals/routes.py` exists too and `:105` says so; the "also" reads as tasks-only); `:82` "AI-proposed plan acceptance …" (AI unverified) and "In the UI, `onClick` triggers the action …" (the rewrite left a bare handler name with no owner); `:86` "This page's context does not name a dedicated status-toggle endpoint." (meta; "This page's context" is not a pattern); `:100` two intro/navigation sentences; `:120` "It groups due dates by local day with `dueAtLocalDay`" (`dueAtLocalDay` maps a due instant to the owner's calendar day for the view filters and the due label, `task-list.tsx:35-56`, `:196`, `:394`; nothing is grouped).

Checked and correct (examples): purpose 4 sentences (approval-gated writes `goals/tools.py:1`, `:157`); `apps/web` layout sentences (all four `apps/web/src/modules/...` paths exist); `core/auth` file list incl. `google.py` (authlib OpenID client, `google.py:11-20`) and the three deletion files; goals and tasks each have `public.py`, `descriptor.py`, `erasure.py`, `tools.py`; 3 diagram edges (`core` → `core/auth`, `modules` → goals, tasks; containment); 3 config rows (`dependencies.py:18`, `:20`; `deletion_routes.py:31`); all 26 route/method/handler pairs (`routes.py:234`, `:241`, `:286`, `:294`, `:617`, `:630`, `:650`, `:698`, `:1031`, `:1133`, `:1153`, `:1186`, `:1208`, `:1237`, `:1256`; `goals/routes.py:62-167`; `tasks/routes.py:63-177`); `GoalActions`/`TaskActions` `onEdit`/`onDelete` and the delete dialogs' `onConfirm` (`goal-detail.tsx:124-147`, `task-detail.tsx:104-109`, `:247-256`); `accept_plan` idempotent replay; "Account deletion is resumable." (`recover_account_deletions`); technology stack 4 sentences; Where-to-Start bullets (`_current_entity_projection`, `_call` 404/409/422, the five tool names `goals/tools.py:190-243` and `run_approved_write` `:88-100`, `_to_task_read`, `csrf` docstring "Issue a client CSRF token and its signed HTTP-only cookie" `routes.py:286-291`, receipt-only status read).

Fixed vs slice11: W "three top-level areas" is gone (the layout is now told per folder, no count). The dangling "… in the range below." is gone (the deletion helpers paragraph is not in this text; Y12 item 3 no longer moves lines up). The Purpose Sources line now holds five resolved whole-file cites (pre-check `[shared:Purpose]()`), and the page-organization sentence no longer carries unrelated whole-file cites. No `apps/web/modules` anywhere on the page (slice11 #11 removed one in prose); the layout prose and the pre-check diagram both used `apps/web/src/modules/...`.

Broken text: `:56-57` the Build/Run section opens with two blank lines and a bare table (intro #9/#10 removed; the "These values control …" sentence was a true summary). `:90` "Account deletion is resumable." stands alone with no Sources line: the paragraph before it was the tail cut, so the deletion endpoints (preview/accept/status) are missing from Main Flows (they are in Where to Start `:117`). `:53` the diagram's Sources line cites `goal-detail.tsx:1-577` for a diagram that no longer has a web node (#6-#8). `:84` cites `goals/public.py:226-279` (`validate_export_fences`) for the accept-plan paragraph (misaligned; same in the pre-check).

### architecture.md (n 161: C 148 / W 3 / V 10)

Removals: 3 meta (#11-#13, right as meta: "The component diagram on this page shows …" ×2, "The endpoint table on this page lists …"), 3 duplicate (#14 right, twin `:48`; #15 right, twin `:97`; #17 right, twin `:111`), 1 dangling (#16 "Its goal client calls the goal endpoints, …", right: its subject #15 went as a duplicate and the same two sentences stand at `:97`), 1 label (#18 `table:http_endpoints`, right), 4 sources-merge (#19-#22, cites kept; each merged line stays under its own paragraph). No tail cut. Line offset: final page line = pre-check line + 26.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :30, :183 | ":30 … internal details such as session persistence stay private to the module." / ":183 Session persistence stays inside this module, and other parts reach it only through the public facade in `core/auth/public.py`." | As slice11 item 2 (carry-over, fifth run): `AuthSession` and `Owner` from `core.auth.models` are imported by 25 files outside `core/auth` (`apps/worker/main.py:31`, `core/system/routes.py:10`, `core/workspaces/routes.py:26`, `modules/chat/routes.py:16`, …), and `modules/tasks/public.py:25` (inside the snapshot) imports `Owner` and queries it (`:156`, `:226`). One item, two sites. |
| :111 | "This repository provides 36 HTTP endpoints across authentication and sessions, owner setup, Google linking, account deletion, goals, and tasks." | Those six groups have 29 routes (`@router` count: `core/auth/routes.py` 15, `deletion_routes.py` 3, `goals/routes.py` 6, `tasks/routes.py` 5), which is exactly the 29-row table on the same page (`:137-167`); the repository as a whole has far more. New. The count check (Y10-3) runs on component pages only and only on numbers below the client-URL count, so it does not see this. |

V: `:38` "Within the backend, dependencies are kept inside each module." (goals imports the tasks facade and tasks imports `core.auth.models`; vague at best); `:42` "The page refers to that table rather than repeating it." (dangling "that table": meta #12 and duplicate #17 took the clause and the sentence that named it); `:48` "This section describes the responsibilities behind those calls rather than redrawing them." (dangling "those calls" after meta #13); `:62` "… and the cursor encode and decode helpers" (they are `core.pagination.encode_cursor`/`decode_cursor`, imported at `tasks/public.py:35`, not part of the facade); `:101` "The deletion flow reads the export snapshot before it accepts the deletion" (`AccountDeletionIntro` offers a download link to `/api/v1/exports/json`, `account-deletion.tsx:42-53`; nothing is read; as slice11 architecture `:77` V); `:111` table intro; `:129` "accepts an AI-proposed plan" (AI unverified); `:195` "Goal reads in the web UI go through `getGoal`." (`fetchGoals` reads the list too; the slice10 over-narrow wording is back); `:216` "the edit form and delete dialog are guarded for non-admin viewers" (slice9/11 V wording again); `:220` "Agent tool writes are controlled by configuration rather than a route guard." (the gate is the `tasks.write` permission, `tasks/tools.py:162`; as slice8-11).

Checked and correct (examples): purpose sentence 1 (snapshot framing, as slice11 `:24` C) and `:34` HTTP-only boundary; `Goal` private (only goals and migrations import it); web client wrappers (6 goals, 6 tasks incl. `fetchTasksByIds`, CSRF headers); the 7 hooks at their lines (`goal-detail.tsx:273`, `:326`, `proposal-review.tsx:249`, `task-list.tsx:275`, `:345`, `task-form.tsx:184`, `task-detail.tsx:268`) and the `refreshCurrentGoal`/`refreshCurrentTask` helpers (`goal-detail.tsx:355`, `proposal-review.tsx:366`, `task-form.tsx:269`, `task-detail.tsx:311`); facade calls (`delete_goal` lazy import and `detach_goal_tasks` `goals/public.py:821`; `delete_task` → `reconcile_task_milestone` `tasks/public.py:834-837`; `create_task_in_uow` under the goal fence); `list_due_within`, lazy `register_task_tools` (`:1123`), `_task_rows_for_goal` (`goals/public.py:453`), `_reconcile_goal` (`:473`); deletion worker paragraph (`limit(4)`, advisory lock, `pg_try_advisory_lock` → `return False` `deletion_worker.py:76-79`, finalize order and account-1 tombstone `:18-57`, `receipt_operation` docstring "without revealing whether any account exists" `deletion_service.py:42-49`); erasure files (`ERASURE_TABLES`, `ERASURE_OWNER`, "must validate the persisted deletion operation first"), `erase_account_data`, `_erase_shared_stage`; 4 generated diagram edges; endpoint paragraphs and all 29 table rows; data paragraphs (`create_goal` `revision=1`, JSON milestones and entity ids `goals/public.py:563-579`; manifest keys `proposal_id`, `content_hash`, `task_ids`, `milestone_ids`, `accepted_goal_revision` `:1095-1101`, `:888-889`; `Task` states; `list_tasks` filters; auth model constraints; `revalidate_account_session`; deletion statuses and seven-day purge; 8 erasure stages and `ErasureProgress`; auxiliary SCAN paging, OAuth state bound, discovery hints `deletion_auxiliary.py:54-109`); route guards (`require_account` / `require_account_write` at `deletion_routes.py:62`, `:89`, `routes.py:634`, `:655`, `:1136`, `:1191`, `:1210`, `:1240`, `:1260`); `update_task` scope, lock order and `commit_with_replay`; config values (`routes.py:67`, `:176-178`, `deletion_routes.py:31-33`, `goals/public.py:114-115`).

Fixed vs slice11: the slice11 W `:157` ("private models are not exposed outside their owners") is now scoped to `Goal`, which is true; the auth half survives as item 2. The dangling "Refer to it for the overall layout." is gone. Merge #29's upward move is gone: `tasks/public.py:569-665` stands under both the scope paragraph `:224` and the lock-order paragraph `:228` (Y12 item 3 keeps both). The diagram labels now read `apps/web/src/modules/account|goals|tasks` (Y12 item 1); slice11 had `apps/web/modules/…`. The generated diagram gained a node `apps/web/locales/en-us` (a component with no edge; a real directory). The V "`multi_workspace_enabled` flag is carried in `scope`" is gone.

Broken text: **three section-anchor Sources lines survive** in Purpose: `:32` "Sources: [Components]()", `:36` "Sources: [Dependencies]()", `:44` "Sources: [Endpoints]()" (pre-check and final identical; slice11 lost the same shape to the repair pass, here no check removed them and no `no_citation_section` issue was raised because they parse as cites). `:42` and `:48` dangling (above). `:58` "other modules call only that facade" is true of goals and tasks calls only; the `Owner` import is item 2.

### component--core-auth.md (n 116: C 111 / W 1 / V 4)

Removals: 2 trigger (#23, #24, both **false**, see Task 3), 1 guard (#25, right as W: it held the slice11 carry-over W item 5), 1 sources-merge (#26, the removed bullet's line folded into the bullet above, `:50`). Line offset: final = pre-check + 26.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :34 | "Its internal state, such as session persistence, stays private to the module." | Same item as architecture `:30`/`:183` (auth persistence "private"; `AuthSession`/`Owner` imported by 25 files outside `core/auth`, and by `modules/tasks/public.py:25` inside the snapshot). Third site of item 2 in this run. |

V: `:52` bullet "Lists sessions for the signed-in user … (`auth_session`, `change_password`, …)" (`auth_session` returns the current session; listing is `list_sessions`, `routes.py:1208`); `:138` "The `auth_session` route updates `csrf_hash`." (only when the CSRF cookie is not current, `routes.py:1166-1181`; as slice11 key_flows `:79`); `:146` "`finalize_account_erasure` … finally deletes the `Owner`" (account 1 is kept as a tombstone, `deletion_worker.py:42-49`; as slice9-11, and the Responsibilities bullet `:58` states the tombstone correctly); `:170` "It also requires recent password reauthentication, and this check may raise an `HTTPException`." (dangling "It": its subject sentence, `_google_link_branch` …, went as #25; read at page scope "It" becomes `core/auth`).

Checked and correct (examples): purpose (Redis throttle and backoff; owner bootstrap; Google; CSRF and origin; resumable erasure); 6 bullets (`_allow_attempt`, `_login_keys`; `setup_status`/`create_owner`; PKCE `code_challenge_method: "S256"` with bounded timeouts `google.py:11-25`; `_new_csrf`, `_lock_owner_session`; five-minute reauthentication `routes.py:425-430`; HTTP-only receipt cookie; erasure recovery incl. the account-1 tombstone); key-file paragraphs (`erase_auxiliary_data` and SCAN cursor `deletion_auxiliary.py:54-65`; `_owned_cache_key(key, scope, mailboxes) -> bool` `:19`; `_table_owner` "without importing its private models", `ValueError` `deletion_cleanup.py:63-68`; sweep docstring; models; "retain only status"; `recover_bootstrap_account_in_uow`; `authenticated_session_ref` 401 `public.py:183-204`; `google_schemas.py`; `__init__.py`); 18-row route table; dependency paragraph (`require_owner_write`/`require_account_write` take `Origin` and `X-CSRF-Token` `dependencies.py:165-218`, `_authorize_owner_write` docstring, `is_instance_operator` `:88`); `_current_session`; data paragraph (status and phase `default="queued"` `deletion_models.py:35-36`); `provision_bootstrap_account_in_uow` ("commits nothing, and lets the caller roll back the entire unit on competing setup" `public.py:41-54`); session state changes (5 of 6); Google link branch writes (`routes.py:981-991`, `:1148`); deletion writes incl. `_erase_database_stage` "up to 16 inventory tables per call, one session and commit per table" and `cursor["table"]` (`deletion_cleanup.py:120-149`); error handling (`_allow_attempt` `per_address > 5 or (action != "login" and global_count > 20)` `routes.py:168-173`; `_login_precheck`; `_csrf_signature`; `_valid_csrf` early returns; `_current_session`; `_account_session` idle raise; `accept_account_deletion` cases; `process_account_deletion` checkpoint recheck raise `deletion_worker.py:113-119`, missing ids `:87-90`, PID `:102-103`; `normalize_account_email`; `_consume_google_state` 503, 2 s, 256 chars, malformed → `None`).

Fixed vs slice11: the carry-over W item 5 (`_google_link_branch` "owner cannot be locked") is gone, removed by the guard check (#25; see Task 4 item 2 on why it fired). "The excerpt contains no symbols." and the table intro are gone. The two misaligned `deletion_auxiliary.py:1-109` cites remain on the purpose and placement paragraphs (`:32`, `:36`; writer choice, same in the pre-check).

Broken text: `:170` dangling "It also requires …", alone under the Error Handling heading's last block with the `_google_link_branch` cite `routes.py:925-993` (the removal took the subject and kept the tail sentence: the guard check removes through `_map_sentences`/`_rebuild`, which has no dangling chain; `_dangling_after` runs only in `_remove_units`, and "It" is still `_PRONOUN_LED` there). Lost with #25: five true `None` conditions of `_google_link_branch` (malformed owner id, subject linked to another owner, session hash mismatch, inactive account, identity checks).

### component--modules-tasks.md (n 142: C 133 / W 0 / V 9)

Removals: 1 duplicate (#28 "The module's facade is `modules/tasks/public.py`.", right, twin `:58`), 3 verb (#29 **false**; #30 right as W, the slice11 #49 sentence again; #31 right as V), 1 sources-merge (#32). Tail cut 1: the last paragraph's Sources line ("Sources: [modules/tasks/routes.py:43-47]() [modules/"). Line offset: final = pre-check + 17.

W: none.

V: `:23` "The REST and agent-tool layers call this facade …" (dangling "this facade": its antecedent #28 went as a duplicate; the duplicate check has no chain); `:62` "The export path is the most involved part of the facade." (unsupported ranking); `:74` "`modules/tasks/public.py` also holds the goal-reconciliation and detach logic." (reconciliation is `reconcile_task_milestone` in `modules/goals/public.py`; tasks only calls it; the cite `public.py:132-139` is `_task_export_scope`); `:116` three sentences "It first calls `_admit` with a lock, … it raises `TaskConflict` … Otherwise it clears each task's `goal_id` …" (all true of `detach_goal_tasks`, `public.py:968-994`, but their subject sentence went as #31, so "It" now reads as `_admit` from the paragraph above); `:122` "It declares association relations to `owner`, `goals`, and `workspaces`." (foreign keys only, `models.py:61-96`; as slice7-11); `:177` "Goal-link lists are bounded." (the next sentence is about `entity_ids`, knowledge-entity references, not goal links); `:219` "`TaskMissing` and `TaskConflict` are re-raised through `_call` after being matched" (`_call` converts them to HTTP 404/409/422; the slice10 "re-raises" V wording is back).

Checked and correct (examples): purpose; 9 responsibility bullets (stale `expected_revision`; soft delete; export recheck "before publication" `public.py:222`; routes; tools; goal locks before task rows; `create_task_in_uow` IDs `uuid5(goal_id, f"accepted:{key}:task:{position}")` `:413`; `ensure_demo_tasks`); key-file paragraphs (`_encode_task_export_cursor` `:120`, `_decode_task_export_cursor` `:127`; `list_due_within`; `_current_entity_projection` skips on `LookupError` and dedupes in order `:284-310`; seed, `_ws_id` `seed.py:34`; `erasure.py`; `__init__.py`); 5-row route table; events declared only; descriptor; `_admit`; columns and defaults (`uuid7`, `inbox`, `[]`, `1`, `models.py:85-99`); web `Task` type omits `workspace_id` and `deleted_at` (`types.ts:9-23`); `create_task` order `_admit(lock=True)` → `_locked_goal_ids` → `create_task_in_uow` → `reconcile_task_milestone` → `commit_with_replay` → `get_task` (`:448-484`); revision increment; soft delete; 4 diagram edges; `list_tasks`; `_task_goal_locator` docstring "without locking, so goal locks can be taken before the task row" (`:525-529`); seed; `validate_entity_references_for_write`; schemas; all error paragraphs (`instants_must_be_aware` allows null `schemas.py:60-65`; `TaskExportPage` 100/100 and the digest pattern `:110-126`; `create_task_in_uow` scope guard `:412-413` and `task_id_conflict` `:415-426`; **`_task_goal_locator` "raises when the locator is missing and the lookup finds no matching task"** `:537-544`; `_require_update_revision`; `update_task` guards `:599-629`; `delete_task` four guards; bulk limits `:869-870`, `:916-917`, `:942-965`; `export_page` raises `:154-157`; `validate_export_fences` raises only on bad input and returns `owner_unavailable`/`snapshot_count_changed`/`record_changed` otherwise `:224-262`; `_admit_seed`).

Fixed vs slice11: both slice11 W on this page are gone. Item 1 (`apps/web/modules/tasks`): the purpose now says "the web frontend lives in `apps/web`". Item 6 (`_task_goal_locator` "no matching goal") now reads "no matching task" (`:189`), which matches the docstring. The `create_task_in_uow` reconciliation W was written again and removed again (#30). The slice11 V `create_task_in_uow` "read, create" row and the `TaskUpdate` near-duplicate are gone.

Broken text: `:23` and `:116` dangling (above; one after a duplicate removal, one after a verb removal; neither check runs the dangling chain). `:219` the last paragraph has no Sources line (tail cut). The diagram (`:142-148`) has no Sources line: merge #32 moved its line (`models.py:26-106`, `public.py:639`, `:831`, `:736-773`) down into the `list_tasks` paragraph's line (`:152`), a merged line placed after a later paragraph (the downward move Y12 item 3 keeps by design; here the diagram loses its cites).

### component--modules-goals.md (n 111: C 99 / W 5 / V 7)

Removals: 1 citation (#27, the reversed range `public.py:942-939`, right). No meta, no merge, no tail cut (slice11 had 12 merges and a cut tail here). Line offset: final = pre-check + 17.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :25, :45, :56 | ":25 … `modules/goals/public.py`, which holds the `GoalService` service layer, the REST route handlers, the agent-tool registration, and the erasure and seed metadata." / ":45 … `public.py`, which holds the service layer, the REST routes, the agent-tool registration, and the erasure and seed-data metadata." / list item ":56 `AccountErasureOwner`, the erasure participant for the goals module." under "The file also contains …" | As slice11 item 4 (carry-over, now three sites): `public.py` has no router (routes are `modules/goals/routes.py:62-167`; `:25` itself ends "Routes are registered in `modules/goals/routes.py`"); `register_goal_tools` and `ensure_demo_goals` are only re-exported (`public.py:55`, `:61`, `:83-84`); `AccountErasureOwner`/`ERASURE_OWNER` live in `modules/goals/erasure.py:8-14` (`grep` finds no `AccountErasureOwner` or `ERASURE` in `public.py`). One item, three sites. |
| :96 | "… so callers reach them only through the `GoalService` facade in `modules/goals/public.py` …" | As slice11 item 3 (carry-over): nothing outside `public.py` uses `GoalService` (`grep` over the clone: the class at `:1126` and its own lines only); routes call the module functions through `_call` and the tools call them directly, which the page says at `:108` ("each delegate to the matching `public` function"). |
| :99 | "These are the only direct write paths for the goal record itself." (after `create_goal` `session.add`, `update_goal`, `delete_goal` `session.delete`) | `accept_plan` assigns `goal.milestones` and appends to `goal.accepted_proposals` in place (`public.py:1089`, `:1095-1101`), and `reconcile_task_milestone` sets `goal.milestones` and `goal.progress` (`:535-536`); the next paragraph (`:105`) says so. New. An exclusivity claim the Y9-6 check misses: its `_OBJECT` needs a verb ("writes …"), and "write paths" is a noun phrase. |

V: `:21` "… acceptance of AI-proposed plans …" and `:34` "Accepts content-bound AI plan proposals once …" (AI unverified, 2 sites); `:45` "The module's public surface is centred on `GoalService` …" (an unsupported ranking of a class nothing calls; the routing claim is the W at `:96`); `:49` list intro; `:93` "The model declares no relations." (no `relationship()`, but foreign keys to `owner` and `workspaces`; as slice11 `:88`); `:127` table intro; `:146` "… and duplicate or unresolved milestone IDs" (`_check_plan_bounds` rejects IDs already present on the goal, `public.py:930-937`; slice11 had "unmatched").

Checked and correct (examples): purpose 1 and 3; `Goal` private in `models.py`; 8 of 9 responsibility bullets (`_create_plan_tasks_and_milestones` `:942`, `reconcile_task_milestone`, the five tool names, export, `list_deadlines_within`, `AccountErasureOwner` in the erasure bullet); 5 of 6 list items (`GoalConflict` `:282`, re-exported `register_goal_tools` and `ensure_demo_goals`, the four schemas imported at `:40-53`); descriptor and `__init__.py`; `lock_owned_goal_links`; `GoalRead.references_fit_goal_bound`; 6-row route table; `_admit` (`admit_scope`, `ALL_SCOPE_TYPES`, `"goal workspace"`, `admin_read_only_on_lock=True`, "keeps this module's private `_admit` name so call sites and tests are unchanged" `:97-111`); columns and defaults (`models.py:88-99`); write and read paragraphs; `accept_plan` milestones and idempotent replay; tools delegate (`tools.py:60-146`); seed; schema bounds (`schemas.py:33`, `:37`, `:40`, `:249-264`); 8-row validator table (`patch_has_mutation` `:78-99`; `task_instants_are_aware` and `references_fit_proposal_bound` `:181-208`); service guards (`create_goal` `:548-551`, `get_goal`, `require_active_goal_link`, `_lock_goal`, `lock_owned_goal_links`, `reconcile_task_milestone` `:497-498`, `:529-534`); revision and plan checks (`accept_plan` 100 entity lock ids `:1073-1074`, `_require_plan_acceptable` `:1008-1033`, `_replay_accepted_plan` `content_hash` `:867-872`, `_check_plan_bounds` 1000/100/task index); export guards in both modules; `_admit_seed`.

Fixed vs slice11: the meta "The `Goal` and `AccountErasureOwner` symbols are also listed for this module." and the navigation sentence are gone; "`input` in `validate_export_fences` raises" (garbled subject) is gone; the export-guard paragraph has its Sources line (slice11 cut tail). AI-proposed: 2 sites against 3. Not fixed: items 3 and 4 (regeneration wrote them again; no check covers either).

Broken text: none new. `:23`, `:27` cite `models.py:1-112` for the purpose and placement paragraphs (misaligned, writer choice). `:121` cites one range `schemas.py:78-98` for a paragraph about three files.

### component--apps-web-modules-account.md (n 56: C 52 / W 1 / V 3)

Removals: 2 meta (#33 "It declares no key symbols.", #34 "The context lists no endpoints or events …", right), 1 guard (#35, see below), 1 count (#36 "The account web feature consumes four HTTP endpoints.", right as W: the module requests ten URLs), 2 sources-merge (#37, #38; identical-paragraph merges, each line stays under its own paragraph). Line offset: final = pre-check + 20.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :122 | "`createReloadActions.discardAndReload` and `createReloadActions.retryLoad` both have a guard on `!latest`. This is an early exit, not an error: no error is raised or shown to the user, and the reload is simply skipped." | Under `!latest` both call `setReloadError(true)` before `return` (`preferences-dialog.tsx:641-644`, `:664-667`): the user sees the reload error. Slice11 item 8 (carry-over, sixth wording). The Y12 guard rule fired on the sentence before it ("When the guard matches, the function exits with a plain `return`.", #35, `plain return`) and left this one: "no error is raised or shown" is not "does not raise an error", and "simply skipped" is not "simply stops". |

V: `:70` "`AccountDeletionIntro` sends a `GET` request to `/api/v1/exports/json`." (a download link, `account-deletion.tsx:42-53`; the browser sends the GET when the user clicks; as slice8-10 V; slice11's wrong purpose "to load the deletion preview" is gone, so W → V); `:55` "The main logic sits in lines 17-21 and 27-74." (line talk); `:110` "The same `min_length` rule appears on two lines of the hook, so the check applies on both lines." (line talk).

Checked and correct (examples): purpose 4 sentences and placement (no path given; slice11 had `apps/web/modules/account`); preferences fields; 7 bullets (`usePreferencesSave`, `useChangePassword`, deletion controller, status polling and fixed keys, Google link after password, `UserMenu`/`initialsOf`, `AppearanceControl`/`SkinPicker`/`AccentPicker`); `deletion-api.ts` incl. the receipt fallback on a thrown, unparseable, 5xx or 401 response (`deletion-api.ts:27-74`); `skin-picker.css`; `index.ts` seven re-exports and "other modules import only from this index" (no non-test file outside the module imports an internal account path; tests mock internal paths); POST/PUT endpoint sentences; the three Google-link state paragraphs (`google-link.tsx:53-97`); error intro; `DELETE` confirmation; 128-char password; 12-char rule; `password.mismatch`; `display_name` `maxLength={80}` and "Used in your dashboard greeting" (`preferences-dialog.tsx:258`, `locales/en-us/preferences.json:28`); `readAccountDeletionStatus` throw; the `!latest` guard exists on both functions; status alert, 404 `noReceipt`, retry hidden after `succeeded`.

Fixed vs slice11: item 1 (`apps/web/modules/account` in prose) is gone. Item 7 (`AccountDeletionIntro` "to load the deletion preview") is gone (V again). The count W is removed again (#36). The meta "in this context" is gone; `:113`'s V ("Two stale-state guards … check `!latest`") now reads "both have a guard on `!latest`" (true). Not fixed: item 8.

Broken text: `:67-69` the Interfaces section opens with a blank line (its first paragraph, #36 + #34, removed). Page title `:1` reads "Web Account Feature (apps/web/modules/account)" (see Task 4 item 1).

### component--apps-web-modules-goals.md (n 68: C 59 / W 0 / V 9)

Removals: 2 meta (#39, #40, clause-level, right as meta; both left a tail, see broken text), 1 verb (#41, **false**, see Task 3), 8 sources-merge (#42-#49; per-line cites folded into one line per paragraph, every line stays under its own paragraph; `api.ts:13-79` joins the table-note line `:70`). Line offset: final = pre-check + 19.

W: none.

V: `:23` "… and it reviews and accepts AI-proposed goal plans", `:37` "Reviews AI-proposed goal plans …", `:68` "… it accepts an AI-proposed plan …", `:108` "Proposal review validates AI-proposed tasks in the UI." (AI unverified, 4 sites); `:36` "`useGoalWriteMutations` … hides the delete dialog from admin viewers" (the hook runs the mutations; the hiding is `!isAdminViewer` in `GoalDetail`'s render, `goal-detail.tsx:466`, `:558`); `:50` "None are listed here." (dangling tail of meta #39); `:55` "It lists no endpoints or events that this component exposes." (tail of meta #40; "It" = the feature, the "lists" was the context's); `:74` "The component reads goal data through `getGoal`." (`fetchGoals` and `fetchGoalsByIds` read too, `goal-list.tsx:7`, `:180`; the slice10 over-narrow wording is back after slice11 had it right); `:78` "Writes go through three functions." (`acceptPlan` also writes, `api.ts:78-87`; read as the Goal-CRUD scope of the table below it).

Checked and correct (examples): purpose and placement (no path error; slice11 `:23` said `apps/web/modules/goals`); barrel `index.ts` (4 components + public API); bullets (`fetchGoalsByIds` `api.ts:22`, `GoalList` `loadNextOwnerPage` `goal-list.tsx:201`, `GoalForm`, `GoalDetail`/`useGoalDetailController`, `deleteGoal` with revision, `usePlanAcceptance`, `asciiProgressBar`); `goal-skin.css`; 6-row contract table and its note; all read and write line references (`goal-form.tsx:277`, `:287`; `goal-detail.tsx:289`, `:307`, `:328`, `:360`; `proposal-review.tsx:358`, `:371`) and the 4-row table; `CurrentGoalReview`; `types.ts` and `public-api.ts`; title, milestone (`maxLength={500}` `goal-form.tsx:55`, `:85`; add disabled `:87`), progress and deadline-offset checks; refresh paths (`ownerFailureKey`, goal-form early return `goal-form.tsx:375-387`); `AcceptError`; `GoalReadStatus`.

Fixed vs slice11: item 1 (`apps/web/modules/goals` in prose) is gone. The meta "The available context does not name any individual functions …" and the "most important file" ranking are gone. Slice11 false removal #62 ("Its only outbound interface …") does not recur: no such sentence in this text. AI-proposed: 4 sites, as slice11.

Broken text: `:50` "None are listed here." alone in Key Files (with a Sources line `index.ts:1-6`), and `:55` "It lists no endpoints …": both are what a clause-level meta removal leaves behind (the slice11 configuration `:25` shape on another page). `:102` lost its last sentence (#41) but reads cleanly. Page title `:1` reads "Web Goals Feature (apps/web/modules/goals)".

### component--apps-web-modules-tasks.md (n 56: C 51 / W 0 / V 5)

Removals: 4 meta (#50 clause-level, right; #51 "The context records five outbound HTTP contracts, one for each task operation." right as meta; #52 right; #53 #52's Sources line, its five `api.ts` cites stay at `:71`), 1 identifier (#54, right as W: `handleSubmit` "stops the submit path with `return_error`"; no `return_error` exists, the guard is a bare `return`, `task-form.tsx:284-289`), 2 sources-merge (#55, #56). Line offset: final = pre-check + 16.

W: none.

V: `:53` "This section covers only the entry point and `fetchTasks`." (page-organization tail of meta #50); `:69` "Status toggling and the other listing and editing actions in this component go through these same operations." (`TaskList` also lists by IDs through `fetchTasksByIds`, `task-list.tsx:12`, `:297`, which is not in the five-row table); `:81` "The model declares associations to the owner, to goals, and to workspaces." (foreign keys only; as slice7-11); `:85` "It re-exports the API client functions and the task types" (only `fetchTasks`, `getTask` and three types, `public-api.ts:3-4`; as slice9-11); `:91` "… the rules below describe what the client enforces before a request is sent." (table intro; the `TaskFields` `dueAt` row is an inline alert, `task-form.tsx:107-110`, not a block).

Checked and correct (examples): purpose and placement (path `apps/web/src/modules/tasks`; separate from backend `modules/tasks`; `index.ts` comment "the only surface other modules should import from"); 7 bullets (`VIEWS` `task-list.tsx:18`, `matchesSelectedView`, `matchesKeywords`; detail components; `TaskForm`/`TaskFields`; `useTaskSaveMutation`; `useTaskToggle` `done`/`todo` and `getTask` after 409 `:345-373`; `useTaskDeleteMutation` and admin read-only; the six wrappers incl. `fetchTasksByIds` and `dueLabel`); `index.ts`; `fetchTasks` (truthy `TASK_FILTER_KEYS`, query string only when present, `api.ts:21-30`); 5-row table; web `Task` type; backend model defaults; `public-api.ts` "without loading the React component graph"; **the 6-row validation table incl. `TaskFields` `dueAt` pattern `/(Z\|[+-]\d{2}:\d{2})$/i`** (`task-form.tsx:54`, `:58`, `:108`, `:287`); the guard sentence `:102` (its antecedent is the "submit-time guard in `handleSubmit`" of `:91`); `refreshCurrentTask` ×2; `TaskReadStatus`; `TaskDeleteError`.

Fixed vs slice11: false removal #72 does not recur: the `TaskFields` `dueAt` regex row is on the page (`:98`; Y12 item 4b). The meta "The available context names no other key symbols" and the `:26` near-duplicate are gone; "Sources: … and …" (the word "and" inside a Sources line) is gone; `:22` uncited-range `index.ts` is now `index.ts:1-5`; the slice11 V `:86` (`handleSubmit` "relies on" description limits) is gone.

Broken text: `:72-75` three blank lines where #52 and its Sources line #53 stood. `:53` the meta tail (above). Page title `:1` reads "Web Tasks Feature (apps/web/modules/tasks)".

### key_flows.md (n 143: C 130 / W 1 / V 12)

Removals: 1 sources (#57, the cut fragment "Sources: [core/auth/public.", right), 2 meta (#58, #59: "The full endpoint list is not reproduced here.", "The generated table in the context holds about 30 more endpoints …", right), 1 stored (#60 "Goal progress is calculated, not entered.", right as W: it is the slice11 item 9 carry-over, see Task 4 item 2), 14 sources-merge (#61-#74; each folds stacked Sources lines under the same paragraph into one; none crosses a paragraph). Tail cut 1: a raw-label Sources line "Sources: [E1][E2][E3][E4][E5][E9][E11][E17]" after the invited-account paragraph (cut away whole; nothing of it reaches the page). Line offset: final = pre-check + 23 (Purpose gains a repair-written Sources line).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :215 | "`create_task_in_uow` and the update path reconcile the task with its goal, and validate entity and goal references before writing." | `create_task_in_uow` adds and flushes the row and calls no reconciliation (`tasks/public.py:390-445`); `create_task` (`:466-475`) and `update_task` do. The same claim was written on modules-tasks and removed there by the verb check (#30; slice11 #49); here the subject is two names joined by "and", and the sentence stayed. New site of an old claim. |

V: `:29` five page-organization sentences ("Each flow is described in the same way …", "Entry Points names …", "Main Flows lists …", "Error Handling covers …", "State Changes covers …") and the Configuration navigation sentence; `:35` "The table below lists the entry points that start the main flows." (table intro); `:80` "… and then deletes the `Owner` record" (account 1 is kept as a tombstone, `deletion_worker.py:42-49`; the page says so at `:223`); `:84` "`recover_account_deletions` … deletes the ones it resolves, so an interrupted deletion can resume" (it deletes only succeeded operations whose seven-day receipt expired and re-drives the pending ones, `:166-202`); sequence message `F->>F: Delete AuthSession, GoogleIdentity, then Owner` (`:98`, same tombstone point); `:137` "`_google_link_branch` reads the `GoogleIdentity` for the email" (it selects by `issuer` and `subject`, `routes.py:945-950`); `:215` "… their cursors are encoded and decoded with validated fences" (the cursor helpers and the fence check are separate steps).

Checked and correct (examples): purpose 3 sentences; 12-row entry table; CSRF entry paragraph; deletion UI (`useAccountDeletionStatusController` `deletion-status.tsx:88`); background consumers; accept/process paragraphs; 4 of 5 sequence messages; `_login_verify`; `auth_session` through `_account_session` (`routes.py:1160`) and "updates `row.csrf_hash` when a CSRF token is issued" (the slice11 V "updates `csrf_hash`" is now conditional and right); `_account_session` `last_seen_at` touch (`dependencies.py:131-133`); logout; reauthenticate; `change_password` hash via `asyncio.to_thread` (`routes.py:676`); Google branches (4 of 5 sentences); `google_unlink`; bootstrap, recovery and invited provisioning; all error paragraphs (`_account_session` 401; `get_active_account`; `_authorize_owner_write` 403 texts and `X-CSRF-Error: invalid` `dependencies.py:199-218`; `_csrf_signature` 503; reauthentication 403; `55P03` → 409; `authorize_account_erasure`; `AccountErasureStageError("data_cleanup_failed")` `deletion_cleanup.py:141-142`; goal guards incl. `update_goal` "title cannot be cleared" / "status cannot be cleared" `goals/public.py:669-672`; task guards; `_call` mapping); 10-row guard table; `_calculate_progress` (2 of 3 → 66.7); `_lock_goal`; erasure authorization and receipt lookup; finalize order and tombstone; 8 diagram edges; completion fields and seven-day expiry.

Fixed vs slice11: item 9 (goal progress "calculated … rather than entered by hand") is gone: this run wrote "calculated, not entered" and the `stored` rule removed it (#60). The slice11 V `_login_verify` scalar/execute inversion, `refreshCurrentGoal` "re-reads", `deletion_status` "looks up unexpired receipts" and the `process_account_deletion → recover_account_deletions` diagram edge are gone. The page-organization meta is still there (5 sentences against slice11's 3). The Purpose section now has a Sources line (`:31`, four whole-file cites written by the repair pass; see Task 4 item 5).

Broken text: every Main Flows paragraph (`:72`-`:155`) ends with its cites inline and then repeats them in a Sources line below (cosmetic duplication, same in the pre-check). `:155` (invited accounts) has inline cites but no Sources line (its line was the cut raw-label tail). No raw label reaches the page.

### configuration.md (n 37: C 26 / W 0 / V 11)

Removals: 7 meta (#76-#82, right; all "provided context" family; #76, #77, #78, #81, #82 are clause-level), 2 sources (#75 "Sources: none in context", #83 "none of the allowed labels cover build or deployment, so no citation can be given.", right: both are repair-pass prose). Issue `no_citation_section:Build and Deployment` (expected: the section has no claim). Line offset: final = pre-check + 15.

W: none.

V: `:19` "It also covers build and deployment and the environments the configuration is set up for." and "They are marked as gaps below rather than filled in." (page organization; the second is the tail of meta #76); `:25` "Each value is shown with its default as written in the source." (table intro, tail of meta #77); `:54`-`:57` "Its default is not shown." ×4 (meta, as slice11 ×3); `:63` "Not covered by the indexed sources." (meta); `:68` "… are the ones most likely to differ between environments …" (speculation) and "The environment values remain undocumented." (meta); `:72` navigation.

Checked and correct: purpose sentence 1; all 16 value rows (as slice11; `RECEIPT_SECONDS` `7 * 24 * 3600` `deletion_routes.py:33`); `ERASURE_OWNER` paragraph (docstring "must validate the persisted deletion operation first", `goals/erasure.py:1-14`); the settings intro; the four setting facts (`multi_workspace_enabled` in `_account_session` and `goals/tools.py:67`; `session_idle_hours` `getattr` and int-not-bool; `public_origin` with trailing slashes trimmed `dependencies.py:49-51`; `secure_cookies` on the receipt cookie).

Fixed vs slice11: the dangling "Those sections only record that gap." and "The cited file below …" are gone; the repair pass wrote "Sources: none in context" and a no-citation sentence instead of a list cite, and both went as `sources` (#75, #83), so no dangling pointer is left. "visible in the context" and "indexed sources" meta: "indexed sources" survives once (`:63`).

Broken text: `:63-65` "Not covered by the indexed sources." then two blank lines before Environments. The clause-level meta removals leave three tails that read as page talk (`:19`, `:25`; and "Some settings are read from the application settings object." `:52`, which reads fine).

### Index pages (n 10: C 8 / W 1 / V 1)

`index--architecture`, `index--flows`, `index--operations`, `index--overview` (1 entry each), `index--components` (6 entries). W: `index--architecture` "… backend modules that expose public facades and keep internal details such as session persistence private." (item 2, fourth site in this run). V: `index--components` web goals "reviewing and accepting AI-proposed goal plans" (AI unverified). The other eight match their pages and the source; `index--operations` no longer claims web-app values (slice11 V), `index--architecture` no longer has the `apps/web/modules` path (slice11 W). Link labels "Web Account Feature (apps/web/modules/account)", "Web Goals Feature (apps/web/modules/goals)", "Web Tasks Feature (apps/web/modules/tasks)" carry the wrong path (labels only, not scored; see Task 4 item 1).

## Totals

| Run | n | C | W | V |
|---|---|---|---|---|
| slice12 | 965 | 870 (90.2 %) | 13 (1.3 %), 8 items | 82 (8.5 %) |
| slice11 | 932 | 842 (90.3 %) | 16 (1.7 %), 10 items | 74 (7.9 %) |
| slice10 | 958 | 868 (90.6 %) | 8 (0.8 %), 7 items | 82 (8.6 %) |
| slice9 | 984 | 897 (91.2 %) | 17 (1.7 %), 14 items | 70 (7.1 %) |

Per page (n/C/W/V): overview 65/53/1/11; architecture 161/148/3/10; core-auth 116/111/1/4; modules-tasks 142/133/0/9; modules-goals 111/99/5/7; web account 56/52/1/3; web goals 68/59/0/9; web tasks 56/51/0/5; key_flows 143/130/1/12; configuration 37/26/0/11; index 10/8/1/1.

W items (8 items, 13 sites):
- (A) auth persistence "private" / "stays inside this module": architecture `:30`, `:183`, core-auth `:34`, `index--architecture` (4 sites; slice11 item 2, carry-over).
- (B) `public.py` "holds the REST routes … erasure and seed metadata", and `AccountErasureOwner` listed as in `public.py`: modules-goals `:25`, `:45`, `:56` (3 sites; slice11 item 4).
- (C) callers reach `Goal` "only through the `GoalService` facade": modules-goals `:96` (slice11 item 3).
- (D) `!latest` guard "no error is raised or shown … simply skipped": account `:122` (slice11 item 8, sixth wording).
- (E) "Each package exposes a public entry point" (`core/`): overview `:38` (new).
- (F) "36 HTTP endpoints" across the six groups (29): architecture `:111` (new).
- (G) "the only direct write paths for the goal record": modules-goals `:99` (new).
- (H) "`create_task_in_uow` and the update path reconcile the task with its goal": key_flows `:215` (new site of the slice11 #49 / slice12 #30 claim).

Reading: W falls from 16 to 13 sites (1.7 % → 1.3 %), still above slice10's 0.8 %. The engine-caused item (wrong `apps/web/modules` path, 4 sites) is gone from all prose, diagrams and summaries, and two carry-overs (goal progress, `_google_link_branch`) were removed by rules. What is left is all model wording: two stable carry-overs that no check covers (A, B: 7 sites, every run since slice8-9), one more carry-over (C), the `!latest` carry-over in a seventh phrasing that the widened rule misses (D), and four new singletons (E-H). V rises 0.6 points: more page-organization meta in key_flows (5 sentences), and ten dangling tails left by clause-level meta removals and by removals with no chain (Task 4). AI-proposed sites: 11 (slice11 13). C is flat (90.2 % against 90.3 %). n is 33 higher: architecture and key_flows are longer; overview is longer than slice11's (but its deletion paragraph was cut).

## Task 2: slice11 W items

| slice11 item | Status | Where in slice12 |
|---|---|---|
| 1 wrong web path `apps/web/modules/…` (4 sites) | fixed (Y12 item 1) in prose, diagrams and summaries | 0 sites in prose; still in the three page titles and their index link labels (Task 4 item 1) |
| 2 auth persistence "private" | still wrong | architecture `:30`, `:183`; core-auth `:34`; `index--architecture` (4 sites, was 2) |
| 3 `GoalService` facade routing | still wrong | modules-goals `:96` (1 site, was 2) |
| 4 `public.py` "holds the routes" | still wrong | modules-goals `:25`, `:45`, `:56` (3 sites, was 2) |
| 5 `_google_link_branch` "owner cannot be locked" | removed, rightly (guard #25) | not on the page; the rule that fired is the Y9-3 "returns `None`" pattern, not Y12 item 2, and the removal took five true conditions and left "It also requires …" dangling (core-auth `:170`) |
| 6 `_task_goal_locator` "no matching goal" | fixed (regeneration) | modules-tasks `:189` "no matching task" (C) |
| 7 `AccountDeletionIntro` "to load the deletion preview" | vague (regeneration) | account `:70` "sends a `GET` request to `/api/v1/exports/json`" (V, as slice8-10) |
| 8 `!latest` guard "does not raise an error … simply stops" | still wrong | account `:122` "no error is raised or shown to the user, and the reload is simply skipped"; the guard rule removed the sentence before it (#35, "plain `return`") |
| 9 goal progress "calculated … rather than entered" | removed, rightly (stored #60) | key_flows wrote "Goal progress is calculated, not entered." and the Y11-6b form caught it |
| 10 "three top-level areas" | fixed (regeneration) | overview layout is told per folder; but see W (E) on the same page |

Counts (10 items): fixed 3 (1, 6, 10), vague 1 (7), removed rightly 2 (5, 9), still wrong 4 (2, 3, 4, 8). None removed wrongly.

## Task 3: removed units (83)

| # | Page | Check | Verdict | Note |
|---|---|---|---|---|
| 1-4 | overview | meta | right (V) | "provided context does not include build or run commands" ×2, "does not name its framework", "does not name any external services" |
| 5 | overview | label | right | the `[context:Repository Layout]() …` section-anchor Sources line |
| 6-8 | overview | diagram | **wrong** (C) | layout edges `A[apps/web] --> G[apps/web/src/modules/goals]`, `--> T[…/tasks]`, `--> AC[…/account]`: containment, true (the folders exist under `apps/web`). New shape caused by Y12 item 1: `_entity` now resolves a label equal to a component's real directory to that component, so these layout edges became "component → component" claims, and no import in the snapshot backs `apps/web` → the web modules (the app shell that imports them is outside the slice). The `core → core/auth` and `modules → …` edges stay because `core` and `modules` resolve to nothing. Nothing lost: `:34` names the same three folders. |
| 9 | overview | meta | right (V) | Build/Run intro |
| 10 | overview | meta | right (V, table intro) | "These values control cookies, CSRF expiry, login throttling, …" |
| 11-13 | architecture | meta | right (V) | "The component diagram on this page …" ×2, "The endpoint table on this page …"; #12 and #13 left tails (`:42`, `:48`) |
| 14 | architecture | duplicate | right (V, twin `:48`) | |
| 15 | architecture | duplicate | right (C, twin `:97`) | |
| 16 | architecture | dangling | right (C, twin `:97`) | "Its goal client calls …" after #15 |
| 17 | architecture | duplicate | right (W, twin kept `:111`) | "36 HTTP endpoints" |
| 18 | architecture | label | right | `table:http_endpoints` |
| 19-22 | architecture | sources-merge | right | stacked lines under the same paragraph |
| 23 | core-auth | trigger | **wrong** (C) | bullet "Validates live sessions on each request, enforcing expiry, idle timeout, and an active complete account (`_account_session`)." True: `_account_session` is the per-request dependency behind `require_account` and checks token, expiry, idle hours, active account (`dependencies.py:109-146`). Y8-5 fires on "on each request" when the named function has facts under a condition; a guard dependency is all conditions. Lost from this page: the expiry check (key_flows `:160` keeps it). |
| 24 | core-auth | trigger | **wrong** (C) | "`_account_session` refreshes `last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`, which limits write volume on each request." True (`dependencies.py:131-133`, 300 s) and states its own condition ("only when"); "on each request" is in the purpose clause. Lost from this page; key_flows `:113` keeps it. |
| 25 | core-auth | guard | right (W) | slice11 item 5 sentence; fired via `_GUARD_CLAIM` "returns `None`" with the guards' exits `return None` (Y9-3), which would also remove a correct "returns `None`" sentence; right here only because the sentence held the owner-lock W. Five true conditions went with it. |
| 26 | core-auth | sources-merge | right as cleanup, **misaligned** | the removed bullet's line (`dependencies.py:109-146`, `_account_session`) adopted into the CSRF bullet's line `:50` |
| 27 | modules-goals | citation | right | reversed range `public.py:942-939` |
| 28 | modules-tasks | duplicate | right (C, twin `:58`) | left `:23` "this facade" dangling |
| 29 | modules-tasks | verb | **wrong** (C) | "It covers owner-scoped export pages with fence validation, a lazy re-export of `register_task_tools`, task create and update with goal reconciliation, …": true list (`create_task` `:466-475` and `update_task` reconcile). The verb check took `register_task_tools` (an item in the list) as the subject and found no `reconcil…` callee under it. Nothing lost (each item is a bullet or paragraph elsewhere on the page). |
| 30 | modules-tasks | verb | right (W) | "`create_task_in_uow` … so that goal links are reconciled in the same transaction" (as slice11 #49) |
| 31 | modules-tasks | verb | right (V) | "`detach_goal_tasks` is the reconciliation entry point …" (a label; it clears `goal_id`); left `:116` "It first calls `_admit` …" with no subject |
| 32 | modules-tasks | sources-merge | right, **moved down** | the diagram's line merged into the next paragraph's line `:152`; the diagram has no Sources line |
| 33-34 | web account | meta | right (V) | |
| 35 | web account | guard | right (V) | "When the guard matches, the function exits with a plain `return`." (true as code, read with the next sentence as "silent"); the W sentence after it stayed (Task 2 item 8) |
| 36 | web account | count | right (W) | "four HTTP endpoints" |
| 37-38 | web account | sources-merge | right | |
| 39-40 | web goals | meta | right (V) | clause-level; tails left at `:50`, `:55` |
| 41 | web goals | verb | **wrong** (C) | "The add control is disabled when the new milestone text is blank or the list is full, and `GoalForm.addMilestone` checks the same 100-item limit before adding." True: `disabled={!newMilestone.trim() \|\| milestones.length >= 100}` (`goal-form.tsx:87`) and `if (!value \|\| milestones.length >= 100) return;` (`:390-393`). The check is an inline comparison, so there is no callee or body word with "check"/"valid"/"limit". **Content lost**: the disabled-add rule and the `addMilestone` guard (the page keeps "A goal can hold at most 100 milestones."). |
| 42-49 | web goals | sources-merge | right | |
| 50-53 | web tasks | meta | right (V) | #50 clause-level, tail `:53`; #53 is #52's Sources line (cites kept at `:71`) |
| 54 | web tasks | identifier | right (W) | `handleSubmit` "stops the submit path with `return_error`" (no such name; bare `return`). The four conditions in it were true; the table rows `:99`-`:100` keep two of them |
| 55-56 | web tasks | sources-merge | right | |
| 57 | key_flows | sources | right | cut fragment |
| 58-59 | key_flows | meta | right (V) | |
| 60 | key_flows | stored | right (W) | goal progress "calculated, not entered" |
| 61-74 | key_flows | sources-merge | right | |
| 75 | configuration | sources | right | "Sources: none in context" (repair) |
| 76-82 | configuration | meta | right (V) | clause-level tails `:19`, `:25` |
| 83 | configuration | sources | right | repair no-citation prose |

False removals: **7 of 83** (#6, #7, #8, #23, #24, #29, #41), or 7 of the 51 non-merge removals (slice11: 3 of 88, 3 of 51). By event: 4 shapes (one diagram block of 3 edges, two trigger sentences on one page, two verb sentences). True content lost: one fact, the web goals add-milestone guard (#41); #23 and #24 lose two `_account_session` facts from core-auth that key_flows still states; #6-#8 and #29 lose nothing. Citations dropped without prose: none (every `path:range` of `pre_check_pages` is on its final page except the reversed `942-939`).

Recurrence of the slice11 false-removal shapes:
| slice11 # | Shape | Recurs? |
|---|---|---|
| 35 | dangling chain on a page-subject opener ("This component …") | no (the one `dangling` removal, #16, is right) |
| 62 | pronoun chain on "Its …" (page subject) | no |
| 72 | identifier on a regex in a table cell | no (`TaskFields` `dueAt` row kept, web tasks `:98`) |

New shapes: diagram check on a layout (containment) diagram after Y12 item 1 (#6-#8); trigger check on "on each request" for a guard dependency and in a purpose clause (#23, #24); verb check with a list item taken as the subject (#29); verb check on an inline comparison guard (#41).

Truncated tails (4):
1. overview "| `REC": a config-table row; the table keeps 3 rows (the other constants are on configuration).
2. modules-tasks "Sources: [modules/tasks/routes.py:43-47]() [modules/": the last paragraph's line; `:219` has none.
3. overview "A signed-in user calls `preview_account_deletion` … (`GET /api/v1/au": the account-deletion flow paragraph; Main Flows ends with "Account deletion is resumable." alone (`:90`), the deletion endpoints are on Where to Start `:117`. `retried_repetition` on the same page.
4. key_flows "Sources: [E1][E2][E3][E4][E5][E9][E11][E17]": a raw-label line, cut away whole; `:155` keeps its inline cites.

Citations (checker): 949; the three name problems are all not real: `deletion_worker.py:136-152` sits inside `process_account_deletion` (60-163), `routes.py:414` inside `_login_verify` (335-417), `recovery.py:77-81` inside `recover_bootstrap_account_in_uow` (from `:16`). Repair calls 3.

## Task 4: Y12 live checks

**Item 1, `apps/web/modules` (no `src`).** Prose 0, diagrams 0 (the architecture diagram now draws `apps/web/src/modules/*`, plus a node `apps/web/locales/en-us`), page summaries 0. Left: the three web page titles (H1) and the three `index--components` link labels. These mislead mildly: the account page's prose never gives a path, so the title is the only path a reader sees there, and the folder does not exist. Should be fixed: build the title and index label from the component's real `component_dir` (or the plan's page title without a path). Side effect of the same item: three false diagram removals on overview (#6-#8, Task 3).

**Item 2, guard and stored rules.** Guard fired twice: #25 (right in outcome, W) through the Y9-3 "returns `None`" pattern, not the Y12 pattern, and that pattern is unsound when the guard's exit really is `return None`; #35 through the Y12 "plain return" pattern, right (V), but the actual W sentence after it ("no error is raised or shown … simply skipped", account `:122`) survived. Stored fired once: #60, right, through the Y11 "calculated, not entered" form.

**Item 3, Sources line placement.** No Sources line moved up into an earlier live paragraph (Y12 holds; architecture `tasks/public.py:569-665` stays under both `:224` and `:228`). One orphan line adopted upward by design but misaligned (core-auth #26: `dependencies.py:109-146` now under the CSRF bullet `:50`). One line moved down (modules-tasks #32: the diagram's line merged into the `list_tasks` line `:152`; the diagram is left uncited).

**Item 5, repair-pass cites.** key_flows Purpose Sources line `:31` (four whole-file cites, absent before checks) is repair-written and kept, in `[path]()` form (the raw `[path](path)` form is not observable in the final page). configuration repair prose was removed rightly (#75, #83).

**Broken-text classes.**
| Class | slice12 |
|---|---|
| raw labels `[C1]`/`[E1]`/`context:`/`shared:`/`table:` | 0 (overview #5 and architecture #18 removed by label check; key_flows raw-label line cut as a tail) |
| bare "Sources:" | 0 |
| glued names | 0 (only true words: "responsibilities", "reauthentication") |
| mojibake | 0 |
| **section-anchor cites** `[Heading]()` | **3**, architecture `:32` `[Components]()`, `:36` `[Dependencies]()`, `:44` `[Endpoints]()`: they parse as cites, so no `no_citation_section` issue and no repair; the label check only knows `context:`/`shared:`/`table:` |
| **dangling openers/tails** | **~10** (slice11 5): clause-level meta tails architecture `:42`, `:48`; web goals `:50`, `:55`; web tasks `:53`; configuration `:19`, `:25`; and sentences left after removals with no dangling chain: core-auth `:170` "It also requires …" (after guard #25), modules-tasks `:23` "this facade" (after duplicate #28), modules-tasks `:116` three "It …" sentences (after verb #31) |

Other (cosmetic): key_flows inline cites repeated in the Sources lines; overview Build/Run section is a bare table after its intro was removed; blank-line runs (web tasks `:72-75`, account `:67-69`, configuration `:63-65`).

## Task 5: remaining W by cause

| Item | Sites | Cause | Code rule without false removals? |
|---|---|---|---|
| A auth persistence "private" | 4 | model wording, carry-over (D-41: importers outside the snapshot) | no; needs whole-repo import facts |
| B `public.py` "holds routes / erasure" | 3 | model wording, carry-over | yes, narrow: a sentence saying file X "holds/contains/defines … routes" when X in the snapshot has no route decorator, or names a symbol as in X when X does not define it |
| C `GoalService` facade routing | 1 | model wording, carry-over | narrow only: "only through `<Class>`" when callers in the snapshot reach the same functions without it |
| D `!latest` "no error … simply skipped" | 1 | check gap (phrase list chases wordings) | yes, better than phrases: flag a silence claim ("no error", "skipped", "silently", "nothing happens") in a guard paragraph when the guard block calls something before its `return` |
| E "each package exposes a public entry point" | 1 | model generalization | no; whole-repo only (2 of 9 core packages have `public.py`) |
| F "36 HTTP endpoints" | 1 | model count | yes: compare a stated endpoint count with the page's own endpoint table rows or the snapshot route-decorator count, on every page (Y10-3 runs on component pages only, below-count only) |
| G "the only direct write paths" | 1 | exclusivity on a noun phrase | yes: extend the Y9-6 object list with "write paths"/"writers" and test against in-place writers (`accept_plan`, `reconcile`) |
| H "`create_task_in_uow` and the update path reconcile" | 1 | verb check missed a compound subject | yes: run the verb check on each name in "X and Y" subjects |

Run-to-run paraphrase: A, B, C are the same claims regenerated each run in new words (8 sites); E, F, G are new singletons that will vary next run. With A-C and E removed from the count, the rule-catchable rest (D, F, G, H) is 4 sites.

## Task 6: verdict

**Not closable.**
- W 1.3 % (13 sites, 8 items) is above the 1 % bar (better than slice11's 1.7 %, worse than slice10's 0.8 %). Most of the excess is model paraphrase and carry-overs (A, B, C: 8 sites; E: 1), but four sites (D, F, G, H) are catchable by sound rules.
- False removals 7 of 83 are worse than slice11's 3 of 88: fails. Four new shapes, three of them caused or exposed by Y12 (diagram containment after item 1) or by existing checks (trigger, verb).
- Broken text is not gone: section-anchor cites (3) and dangling tails (~10, up from 5).

Must-fix:
1. Diagram check: do not read layout/containment edges (a parent directory to its own child directory, or a diagram under a layout heading) as dependency edges (#6-#8, Y12 item 1 side effect).
2. Trigger check: skip when the sentence states its own condition ("only when …"), when "on each request" is in a purpose clause, or when the named function is a per-request guard dependency (#23, #24).
3. Verb check: take the grammatical subject, not a name inside a list (#29); count an inline comparison guard (`>=`, `<=`, `!x`) in the body as a check (#41); check each name in a compound subject (H).
4. Dangling chain on every removal path (guard, verb, duplicate via `_map_sentences`/`_rebuild`) and after clause-level meta removals.
5. Drop section-anchor cites `[Heading]()` (cite text that is not a path) like the `context:` labels, and raise `no_citation_section` when none is left.
6. Page titles and index labels from the real `component_dir` (or no path).

Optional: Y9-3 "returns `None`" should not fire when the guard's exit is `return None`; replace the item-8 phrase list with the guard-block rule (D); endpoint-count check on every page and above-count (F); "write paths" in the exclusivity objects (G).
