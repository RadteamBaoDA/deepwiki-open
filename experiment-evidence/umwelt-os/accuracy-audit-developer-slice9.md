# Accuracy audit, developer pages slice9 (design wiki)

Source of truth: clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c` (working tree has 3 modified scripts outside the slice; not used).
Pages: `slice9-design_pages/` (15 pages, model `claude-haiku-5-5`, engine v2, comprehensive, included dirs tasks/goals/auth/account/en-us).
Method: as in `accuracy-audit-developer-slice8.md` (and slice7). Unit = one sentence, table row or Mermaid edge. Headings, code blocks, file lists and Sources lines are not units. C correct, W wrong (contradicted by source), V vague or unverifiable (includes meta text, near-duplicates and broken text). Counts by hand, about ±5%. A wrong sentence that the page repeats verbatim (or nearly) is scored W at each site but listed once as an item.
Audit date: 2026-12-11. Read only. No `.env` read. No page or repo changed. This file is the only output; it is written page by page (a stopped session leaves the pages done so far).

Generator facts (from `slice9-design_run_report.json`): `removed` = identifiers 3, meta_lines 28, diagram_edges 0; `removed_units_total` 40 (checks: meta 29, duplicate 4, identifier 3, citation 2, label 1, verb 1; no count, raise, trigger, guard, caller or exclusive unit fired); `rewritten_units` empty (the count rewrite is gone); `truncated_tails` has 5 entries (overview, architecture, modules-goals, modules-tasks, key_flows); issues: `tail_cut` on those 5 pages, architecture `retried_unusable`, key_flows `retried_repetition`. Citations: 932, file 100 %, range 100 %, names 97.9 % (1 problem: web goals `goal-form.tsx:171`). `citations_final` 795/795 grounded. 5 pages have no citation (the index pages).

Line numbers below are lines in `slice9-design_pages/<page>.md`.

## Task 1: page-by-page scoring

### architecture.md (n 157: C 140 / W 2 / V 15)

Removals: 3 meta, 3 duplicate, 1 label, 2 identifier (see Task 3). The page is a new text since slice8 (Purpose now carries copies of the Components/Dependencies sentences; the duplicate check took three of them, not all).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :40 and :184 | "Session storage is private to `core/auth`, so other code reaches it only through the package's public interface." (said twice; :184 "and other code reaches it only through the public interface") | `apps/worker/main.py:31` imports `AuthSession` and deletes rows directly (`:475-487`); `core/system/routes.py:10` and `core/workspaces/routes.py:26` import the model. Slice8 W architecture:152, unchanged. The Y9 exclusive pattern now matches "private to"/"only through", but the check needs a read/write fact in the snapshot that contradicts it, and the counter-files are outside the indexed slice (fix report item 6). |

V: `:28` "The divided parts are …" (dangling: meta #7 "This page describes how the repository is divided into parts…" was removed; the noun phrase "The divided parts" now has no antecedent) and "For a broader view …, see Repository Overview." (navigation; the link was also stripped to plain text); `:30` "Mutating calls add CSRF headers." (exact copy of the sentence at `:50`; 5 words, below the near-duplicate floor of 8 words, and the exact-duplicate check did not take it); `:32` "Its goal feature module calls the goal REST endpoints: …" (dangling "Its": duplicate #12 removed "The web frontend reaches the backend only over HTTP." from Purpose; also a near-copy of `:95`); `:44` "The dependency between parts is also shaped by route-level authorization." (vague, and "also" dangles: the next sentence, identifier #14, was removed); `:128` two meta sentences ("The HTTP endpoints are listed in the generated table, which already appears on this page." and "This section groups the same endpoints by resource and does not repeat the table.", the second also false: the table is at `:150-180`); `:142` "`accept_plan` … accepts an AI-generated plan" (unverified "AI", as slice8); `:184` three near-copies of `:40` ("Persistence is split by module.", "Core auth owns owner accounts, persisted owner sessions, and Google identity links.", "Goal and task data live in their feature modules."; the second has a different clause split, so Jaccard < 0.9); `:212` "Goal reads go through `getGoal` in the web proposal review and through `list_deadlines_within` …" (over-narrow: `get_goal`/`list_goals` routes, `GoalDetail`, goal tools also read goals); `:255` "guarded for non-admin viewers" (as slice8; the guard is `!isAdminViewer`, i.e. the controls are hidden from the admin viewer, `task-detail.tsx:357`, `:405`) and "registered under the `tasks.write` permission through configuration" (the permission is a literal on the tool definition, `tools.py:162`, not configuration; as slice8); `:259` "`multi_workspace_enabled` is passed through the scope on every call" (it is a separate keyword argument next to `scope`, `tasks/public.py:575`).

Checked and correct (examples): diagram edges (web goals → web tasks via `goals/types.ts:3`; goals ↔ tasks lazy imports `goals/public.py:462,495,552,…`; tasks → core/auth `tasks/public.py:25`); `GoalService` `goals/public.py:1126`, `TaskService` `tasks/public.py:997`; tool registration on `ToolRegistry` with `run_approved_write` (`goals/tools.py:88-100`, `tasks/tools.py:55-67`); web goal/task endpoint mapping (`goals/api.ts:13,18,44,56,69,79`, `tasks/api.ts:29,34,60,72,85`); account table (POST deletion `deletion-api.ts:32-40`, `useChangePassword` POST `/api/v1/auth/password` `change-password-dialog.tsx:27,39`, `usePreferencesSave` PUT `preferences-dialog.tsx:393,408`; the export row lists a GET, which a download link is); `dependencies.py` imports and `request.app.state.settings` (`:10-16`, `:123-137`); `reconcile_task_milestone` lazy import, `linked_task_completion`, `select`/`Goal`/`Scope`/`deepcopy` (`goals/public.py:486-537`); all endpoint paragraphs and all 29 table rows; `get_demo_owner_id` id 1 / `RuntimeError` (`public.py:159-164`); owner constraints (`models.py:29-48`, normalized email, account state, owned default workspace FK); `Goal` docstring "Private SQLAlchemy persistence models", JSONB fields (`goals/models.py:1`, `:96-106`); `create_goal`/`update_goal` (`:540-592`, `:656-715`); `accept_plan` manifest fields and `_replay_accepted_plan` (`:1052-1100`); `Task` docstring facts (`tasks/models.py:26-34`); `revalidate_account_session` (`public.py:129-156`); deletion statuses, `authorize_account_erasure` (queued/running/failed + `disabled`, `deletion_service.py:15-39`), worker docstring and `limit(4)` (`deletion_worker.py:166-202`); the 7 stage edges (`deletion_cleanup.py:200-240`); account route levels (`routes.py:634,655,1136,1191,1210,1240,1260`, `deletion_routes.py:62,89`); checkbox `disabled={isAdminViewer || toggleMutation.isPending}` (`task-list.tsx:184`); `update_task` lock order and revision (`tasks/public.py:578-639`); constants; erasure tables, `erasure_order` 60, descriptors (`goals/erasure.py:12`, `tasks/erasure.py:12`, `goals/descriptor.py:39`, `tasks/descriptor.py:12-14`).

Fixed vs slice8: architecture:78 W (export link read as the deletion preview) is gone; the export now appears only as a table row with method GET, which is right. The slice8 V ":44 It is not redrawn here" is gone (meta #8, #9 took both "component diagram" sentences). The "The generated lists each route…" label breakage is gone (the label `table:http_endpoints` was cut inside the sentence, leaving a whole sentence).

Broken text: `:28`, `:32`, `:44` (above). Sources lines: `:34`, `:36`, `:38` are three stacked lines after `:32` (the first cites `core/auth/public.py` and `modules/goals/public.py` for a paragraph about web goal calls); `:52-58` four lines after one paragraph; `:62-64`; `:68-70` (`:70` cites `core/auth/public.py:300-349`, `lock_account_lifecycle`, which no sentence near it mentions); `:188-190` two lines for `:186`. The last cite of the Sources lines `:249`, `:253`, `:257`, `:261`, `:265` is a bare `[path:line]` with no link (`[core/auth/routes.py:1260-1260]`, `[modules/tasks/routes.py:180-180]`, `[modules/tasks/tools.py:162-162]`, `[modules/goals/tools.py:67-67]`, `[modules/goals/public.py:114-115]`). `:267` has no Sources line: it is the cut tail (Task 3). Diagram labels `apps/web/modules/*` lack `src/` (as slice7/8).

### component--core-auth.md (n 147: C 138 / W 3 / V 6)

Removals: 1 meta unit (#16, see Task 3).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :30 | "It also covers account deletion, including the auxiliary cleanup that runs after the database phase." | `auxiliary` is the *first* erasure stage: `queued` → `auxiliary` → `remote` → `graph` → `storage` → `shared` → `database` → `references` → `verify` (`core/auth/deletion_cleanup.py:201-238`). The page's own `:63` ("runs after a PostgreSQL checkpoint phase") is right: inside `erase_auxiliary_data` the saver-checkpoint page step runs before the Redis SCAN (`deletion_auxiliary.py:69-72`). The writer merged "checkpoint" into "the database phase". New. |
| :203 | "`accept_account_deletion` applies four raising guards in order. It rejects a missing token, a wrong `current_password`, an already existing deletion request, and any remaining blockers." | The order in code is token (`deletion_routes.py:100`), password (`:104-109`), **blockers** (`:111-113`), **existing request** (`:114-116`). The four checks are right; the stated order swaps the last two. New (slice8 listed the four raise sites without "in order"). |
| :215 | "`_google_link_branch` … returns `None` after a rollback when … the owner or auth session cannot be locked …" | `routes.py:954-956` returns `None` only when the owner row is missing; a busy owner lock raises 409 (`_lock_owner` → `_raise_if_owner_lock_busy`, `:432-468`), and `_lock_auth_session` raises 409/401 (`:475-493`), it never returns `None`. Slice8 W core-auth:235, unchanged. The rest of the paragraph is right (malformed owner id returns `None` without rollback, `:943-944`; `_require_recent_reauthentication` can raise, `:972`). |

V: `:34` "Its erasure logic sits in `core/auth/deletion_auxiliary.py`." (over-narrow: the stage dispatch is `deletion_cleanup.py:186-240` and the worker `deletion_worker.py`; `deletion_auxiliary.py` holds only the auxiliary stage) and the navigation sentence; `:92` "The table below lists every endpoint the package provides." (table intro; true, all 18 are listed); `:127` "Other modules call the dependencies in `core/auth/dependencies.py` rather than these functions directly." ("these functions" has no antecedent in the paragraph); `:133` "None are documented here." (dangling: meta #16 "The provided context defines no events, message topics, or outbound calls…" was removed; the 7a pronoun rule does not list "None"; as slice8 `:131`); `:160` "`finalize_account_erasure` … deletes the `Owner` row" (account 1 is kept as a sanitized tombstone, `deletion_worker.py:42-49`; as slice8).

Checked and correct (examples): router prefixes `/api/v1/auth` and `/api/v1/auth/account` (`routes.py:63`, `deletion_routes.py:30`); invitation enrollment through `google_start` purpose `invitation` (`routes.py:708-733`); `_lock_owner_session` (`:496`); `erase_auxiliary_data` docstring and cursor (`deletion_auxiliary.py:54-109`), `_owned_cache_key` (`:19`); models define no functions; `google_schemas.py` four classes; 18-row route table; `require_account_write` origin 403 "Origin is not allowed", CSRF 403 with `X-CSRF-Error: invalid` (`dependencies.py:165-186`); `derive_key(secret, "csrf-hmac")` (`:35-41`); `require_owner` → `_current_session` operator-only (`:93-106`, `:149-155`); four tables and the 4-row entity table (`models.py:27,68,92`, `deletion_models.py:17`, fields `:30-46`); provisioning (`public.py:41-54`, `:352-405`); `_login_verify` adds an `AuthSession` (`routes.py:405-416`), `reauthenticate` sets `reauthenticated_at` (`:646`), touch throttle (`dependencies.py:131-133`); `change_password`, `_google_link_branch` writes (`:976-991`); `accept_account_deletion` writes (`deletion_routes.py:116-128`); database stage one commit per table, index in `cursor` (`deletion_cleanup.py:115-151`); Redis counters `expire(key, 120)` (`routes.py:158-161`); 14-row guard table incl. `_login_precheck` `isinstance(remaining, int) and remaining > 0` (`:191-205`); `_allow_attempt` 5 / 20 non-login (`:168`); `normalize_account_email` limits 320/64/one `@` (`public.py:22-38`); `_consume_google_state` 2 s / 503 / `None` (`routes.py:996-1015`).

Fixed vs slice8: core-auth:135 W ("six tables") is gone: `:137` says "four tables", which is right (the count rewrite was removed). The slice8 V `:139` ("association to `owner`"), `:159` (`csrf_hash` without condition), `:179` (`receipt_operation` reads the Owner) and `:210` ("in two cases") are not in this run's text.

Broken text: `:133` (above). Sources `:123` cites the 18 route decorators for the `:121` paragraph about runtime dependencies, and `:125` (the real cites, `dependencies.py:25-77`) follows it: two lines, the first misaligned. `:129`/`:131` stacked (the second whole-file). `:191`/`:193`: `:193` repeats the first two cites of `:191`; `:191` carries the cites of the whole guard table, `:195` and `:199` paragraphs after the rate-limit paragraph.

### component--modules-tasks.md (n 119: C 113 / W 1 / V 5)

Removals: 1 meta, 1 duplicate, 1 verb (see Task 3). Tail cut: the Sources line of the last paragraph (`:172`).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :160 | "`_task_goal_locator` throws when the goal locator is missing or refers to a goal that no longer exists." | `modules/tasks/public.py:537-544` raises `TaskMissing` when no live *task* exists (docstring `:526-529`); a missing goal link returns `None` (`:545`) and no goal lookup happens there. Slice7 W tasks:153 and slice8 W tasks:180, same words. The page gets it right in `:131` ("reads `goal_id` without a lock"). Not a guard-exit case (it is a raise with the wrong condition subject), so the Y9 guard check does not cover it (fix report item 3). |

V: `:75` "The summary lists no separate key symbols for this file." (meta survivor: "The summary lists" is not a pattern); `:115` "The model declares associations to the owner, goals, and workspaces." (foreign keys only, `models.py:61-75`; as slice7/8); `:123` "That function reads existing state with `session.scalar` …" (the read runs only when an `idempotency_key` is passed, `public.py:409-426`; as slice8); `:154` "A `TaskMissing` is re-raised …, a `TaskConflict` is re-raised …, and a `ValueError` is re-raised as well." (each is translated to an `HTTPException` 404/409/422, `routes.py:43-60`; "re-raised" is guard-fact vocabulary and hides the mapping that `:43` states correctly); `:157` "It also throws if a live task already matches the lookup." (the check is on the server-derived ID with no `deleted_at` filter, so a tombstoned task also triggers `task_id_conflict`, `public.py:415-426`).

Checked and correct (examples): all 8 responsibility bullets (`_call` 404/409/422 `routes.py:39-60`; tool registration filters by `allowed_names`, `tools.py:135-150`; `_locked_goal_ids` before task rows `:368-387`; `_ws_id` `seed.py:34`); facade paragraph and symbol bullets (`register_task_tools` lazy re-export `public.py:62,87`, `list_due_within` used by `modules/automations/producers.py:289`; `_current_entity_projection` `:284-310`); seed and `_admit_seed` (`seed.py:17-36`, `:106-150`); 5-row route table; descriptor events declared only (`descriptor.py:25`); `detach_goal_tasks` (`:968-994`); `_admit` (`:91-114`); column list and defaults; `create_task` flow and `validate_entity_references_for_write` → `ValueError` (`:340-365`, `:448-484`); soft delete and the `deleted_at IS NULL` filters (`get_task` `:668-684`, `list_tasks` `:736-773`, locator `:530-543`, export scope `:132-139`); TaskCreate/TaskUpdate/TaskFilter validators (`schemas.py:18-81`, `:160-167`), including **`TaskCreate.due_at_must_be_aware` rejects naive datetimes** (`schemas.py:26-32`), which slice8 lost; `create_task_in_uow` idempotency guards; `update_task` guards (`:599-629`); `_require_update_revision` (`:548-566`); `delete_task` raise sites (`:786-828`); bounded lookups (`:869-870`, `:916-917`, `:942-965`); export raise sites and error results (`:154-157`, `:224-256`); export schema limits (`schemas.py:113`, `:125-126`).

Fixed vs slice8: the two slice8 false removals are restored. The `due_at_must_be_aware` rule is back (`:145`), and the orphan Sources line and dangling "the same" (slice8 `:160`, `:165`) are gone. `validate_entity_references_for_write` "raise a `ValueError`" is back (`:123`). The slice8 V `:117` ("declares no relations, so the browser holds a read-side copy"), `:137` ("rule set") and `:204` (the guard-exit hint "nothing is thrown") are not in this run's text. The meta survivor `:27` ("The text does not describe the function of the `apps/web` component…") is gone.

Broken text: `:25`/`:27` two Sources lines after the one-sentence paragraph `:23` (the first belongs to `:21`). `:65`/`:67` the same whole-file line twice, then `:69` the real cite for `:63`. `:172` no Sources line (cut tail).

### component--modules-goals.md (n 107: C 102 / W 1 / V 4)

Removals: 2 meta units (#17, #18). Tail cut: the Sources line of the last paragraph (`:138`); all of its cites are given inline in the paragraph, so nothing is lost.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :90 | "Reads go through the `GoalService` facade over an async SQLAlchemy session." | `GoalService` (`modules/goals/public.py:1126`) has no caller outside its own file (repo-wide grep, tests excluded). Goal reads go through the module functions: routes call `public.list_goals` / `public.get_goal` (`modules/goals/routes.py:77`, `:113`), tools call the same (`tools.py:63`, `:76`). Slice7 W goals:85 and slice8 W overview:101, now as a read claim. Not caught: the Y9 caller rule needs both names to be code spans of known functions; "Reads" is prose (fix report item 5). |

V: `:25` "It … depends on the core auth and account-lifecycle code." (`modules/goals` imports nothing from `core/auth`: its `core` imports are `database`, `ids`, `workspaces`, `realtime`, `erasure_sql`, `tools`, …; the descriptor declares `dependencies = ("tasks",)`, `descriptor.py:17`; the link to auth is indirect through `core.workspaces`; slice8 had removed the similar "depends on the core and auth layers", it is back); `:79` two meta sentences ("The table below lists the write paths…", "Each entry names the operation…"); `:104` "Each page carries a content digest." (each record *fence* carries `content_digest`, `schemas.py:245-250`; the page has no digest of its own).

Checked and correct (examples): responsibility bullets (tools `goals.list/get/create/update/delete`, `tools.py:190-243`, writes via `run_approved_write` `:88-100`; `AccountErasureOwner` `erasure.py:8-14`); `lock_owned_goal_links` (`public.py:424-450`); `GoalRead.references_fit_goal_bound` (`schemas.py:130-138`); 6-row route table; `_admit` docstring and arguments incl. `ALL_SCOPE_TYPES`, `admin_read_only_on_lock=True` (`public.py:88-111`); `Goal` columns, no relationships; write table (`delete_goal` → `session.delete(goal)` `:829`); **`_get` and `_list` delegate to `public.get_goal` / `public.list_goals`** (`tools.py:63`, `:76`); seed (`seed.py:104-158`); DTO bounds (`schemas.py:33-98`, `:176-208`, `:249-264`); `create_goal` / `update_goal` / `delete_goal` guards (`public.py:548-551`, `:656-691`, `:809-820`); plan-acceptance guards (`:867-872`, `:905-938`, `:1016-1033`, `:1073-1074`); `require_active_goal_link`, `_lock_goal` → `GoalMissing` (`:383-421`); export and seed guards.

Fixed vs slice8: goals:126 W ("`_get` also delegates to `public.get_goal`, but only tests use it") is gone; `:94` now lists `_get` among the tool functions with no test-only claim (Y9 item 4: the same-file registration now counts as a caller, so the writer hint is no longer "test-only"). The slice8 V "acceptance of AI-proposed plans" (`:21`, `:38`) is gone from this page: `:21` and `:33` say "plan acceptance" / "plan proposals".

Broken text: `:23` and `:27` cite the same whole-file `descriptor.py:1-42` for two different paragraphs. The write table `:81-88` has no Sources line of its own; its cites (`public.py:564-581`, `:716-722`, `:829`, `:1089`, `:535-537`, `seed.py:131-155`) are on `:96`, after the tools paragraph, and the tools cites follow on `:98`. `:92` first cite `public.py:734-736` is `get_goal`'s signature, fine. `:106` cites `schemas.py:130-138` (`GoalRead`) for the export payload models (misaligned).

### key_flows.md (n 130: C 116 / W 4 / V 10)

Removals: 3 meta units (#31-#33). Issues: `retried_repetition`, tail cut (the Sources line of `:100`). No Mermaid diagram of flows; one 5-edge state diagram at `:173-180`.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :28 and :84 | ":28 … each later request rotates the session's CSRF hash." / ":84 Each later request resolves its cookie through `auth_session`, which reads the AuthSession via `_account_session` (line 1160) and rotates `row.csrf_hash` (line 1180)." | `auth_session` is the handler of `GET /api/v1/auth/session` only (`core/auth/routes.py:1153`), not a per-request step (other requests go through `require_account` / `_account_session`, `dependencies.py:157-162`). It rotates `csrf_hash` only when the CSRF cookie is not current (`routes.py:1166-1181`; read-only otherwise). Slice8 had this as V ("The `auth_session` route updates `csrf_hash`", no condition); the writer now says "each later request", which is wrong. One item, two sites. |
| :92 | "`_google_login_branch` reads the GoogleIdentity by email (`core/auth/routes.py:899-904`)." | The cited lines select `GoogleIdentity.owner_id` by `issuer == GOOGLE_ISSUER` and `subject == subject` (`routes.py:899-904`); no email lookup. New. |
| :150 | "Goal progress is computed from milestones, not stored as a manual value." | `manual_progress` lets the owner set `progress` directly (`modules/goals/public.py:525`, `goal.progress if goal.manual_progress else _calculate_progress(...)`; `create_goal` `:571-573`; `GoalCreate.progress` `schemas.py:37`). Slice7 W key_flows:194, slice8 W key_flows:121, reworded again. Over-general negative (no rule in Y9, by design, fix report concern 9). |

V: `:28` "As an example, …" (also dangling: meta #31 "This page describes the main runtime flows…" was removed, so "As an example" has no frame); `:32` four meta sentences on page organization ("Each flow is read in the same order.", "Its entry point comes first…", "The Main Flows section then lists…", "Error Handling covers … and State Changes covers …"; not meta patterns); `:38` "The table lists the HTTP entry points that appear in the source." (table intro); `:84` "`_login_verify` reads the Owner by email (`session.scalar` at … 355, with a `session.execute` fallback at line 366)" (the email read *is* the `session.execute` at `:364-366`; the `session.scalar` at `:355` reads owner 1's hash when no identifier is given; "fallback" inverts them) and "Before admission, `lock_account_admission` reads the Owner and AuthSession under lock" (its callers are workspace code, `core/workspaces/access.py:273`, `public.py:112`, not the login flow this paragraph describes; as slice8); `:171` "The diagram below shows that transition." (meta) and "They are shown only as a single entry point." (dangling "They": meta #33 "The earlier phases are not defined in the provided text" was removed; the 7a rule lists "They" but the sentence before it was kept, so it did not fire); `:182` "A completed erasure keeps only the operation record …" (account 1 keeps a sanitized `Owner` tombstone, `deletion_worker.py:42-48`, which the page's own table `:165` says).

Checked and correct (examples): 29-row entry table; UI entry components (`AcceptPlanButton` `proposal-review.tsx:312`, `ConfirmAcceptDialog` `:160`, `AccountDeletionSection` `account-deletion.tsx:28`, `vm.remove.mutate` `goal-detail.tsx:572`); worker entry points; AuthSession add (`routes.py:405-414`), touch throttle, `revalidate_account_session`, logout, reauthenticate; bootstrap/recovery; `_google_link_branch` writes (`:945-991`), `google_unlink`, invited account (`public.py:386-397`); `change_password`; deletion request writes (`deletion_routes.py:126-128`); session guards and 401/403/409 texts (`dependencies.py:109-146`, `routes.py:425-493`); `_csrf_signature` 503 text (`dependencies.py:54-58`); `authorize_account_erasure` (`deletion_service.py:15-39`); 13-row guard table (incl. the IANA timezone message `tasks/public.py:746-747`, `task_id_conflict`); rollback and re-raise as `TaskConflict` (`tasks/public.py:653-655`, `:844-846`), `delete_goal` → `GoalConflict` (`goals/public.py:827-828`); `AcceptError` keys and refresh (`proposal-review.tsx:99-144`, `:366-377`); `_calculate_progress` and its docstring note (`goals/public.py:296-302`); `_lock_goal`; finalize table incl. the account-1 tombstone (`deletion_worker.py:18-57`); finalize docstring "Caller owns the per-operation advisory lock".

Fixed vs slice8: key_flows:49 ("29 endpoints", count rewrite) gone; :69 (`_get` only tests) gone; :87 (`_require_recent_reauthentication` "protects … account deletion") gone; :136 ×2 ("Session and CSRF checks do not change stored state", "changed only by the login and session paths") gone; `:84` now states the `last_seen_at` write with its throttle condition. The slice8 V "AI plan acceptance" sentences (`:26`, `:37`) are not in this run's text. Of these, only the count fix comes from a Y9 rule; the others are different writer text.

Broken text: `:28` and `:171` (above). `:34` Sources (`public.py:141-147`, `revalidate_account_session`) sits after the meta paragraph `:32` and belongs to nothing there. `:108`/`:110` identical Sources lines; `:140`/`:142` stacked (the second a subset); `:184`/`:186` stacked (the second a subset). `:100` has no Sources line (cut tail, Task 3).

### overview.md (n 72: C 66 / W 1 / V 5)

Removals: 6 meta units (#1-#6). Tail cut: "Reconciliation and export of go" (the start of one more sentence or paragraph; see Task 3).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :76 | "Account preferences and password changes use `change_password`." | Only the password change does (`core/auth/routes.py:650`). Preferences are saved with `PUT /api/v1/settings/preferences` (`apps/web/src/modules/account/preferences-dialog.tsx:405-410`, `usePreferencesSave`), a settings route outside `core/auth`. The page's own sentence two lines later describes the preferences handlers separately. New; same shape as slice8 overview:81 (one subject joined to another's handler). |

V: `:52` "It does not show how to build or start the application." (dangling "It" and meta: meta #4 took the first half "The provided context contains no build files, run scripts, or README, so", leaving "it does not show…" with a capital) and "Their current values are:" (dangling "Their": meta #5 "The context does list configuration constants…" was removed; the list after it is right); `:66` "The HTTP endpoints below are the contracts the web frontend calls." (meta; no table follows, the "Consumer column" sentence after it was removed as #6); `:105` "The material names no database or external service explicitly." (meta, and false: the code names Redis, `from redis.asyncio import Redis`, `core/auth/routes.py` and `deletion_auxiliary.py:9`, and PostgreSQL, `deletion_auxiliary.py:61`, `routes.py:441`); `:129` navigation sentence.

Checked and correct (examples): layout bullets and the 5-edge layout diagram; the 7 configuration bullets (`dependencies.py:18,20`, `routes.py:67,176-178`, `deletion_routes.py:31,33`, `goals/public.py:114-115`, `goals/descriptor.py:39`, `tasks/descriptor.py:14`); auth, Google and deletion route paragraphs; the 4-message deletion sequence diagram; UI handlers (`onOpenChangePassword` `user-menu.tsx:129`, `submit` `change-password-dialog.tsx:82`, `PreferencesForm`/`PreferencesStatusPanels` cancel `preferences-dialog.tsx:120-122`, `:300-302`, deletion preview retry `account-deletion.tsx:88-95`, `onCreateGoal` `goal-list.tsx:215`, `GoalActions` `goal-detail.tsx:220-229`, `DeleteGoalDialog` `:90`, `AcceptPlanButton`/`ConfirmAcceptDialog`, `handleSubmit` `task-form.tsx:284,292`, `TaskActions` `task-detail.tsx:100`, `DeleteTaskDialog` `:212`); technology sentences; Where-to-Start entries (`get_active_account` rollout rule `public.py:57-75`, `csrf` docstring "signed HTTP-only cookie" `routes.py:286-291`, goals `_current_entity_projection` `:355-380`, goals `_call` 404/409/422, tool registration, `_to_task_read`).

Fixed vs slice8: overview:81 W ("goal and task routes delegate to the goals module's service facade") and overview:101 W (`GoalService` handles create/update) are not on this page (the `GoalService` claim moved to modules-goals `:90`, see there). The slice8 V `:24` and `:147` ("AI-proposed") and `:141` ("public surface" said of a private helper) are gone; `:127` ("It also does not describe the `apps/web` component…") is gone. The goal/task flow table is gone; flows are prose now.

Broken text: `:52` (above). `:48` Sources line with no sentence (`dependencies.py:49`, `tasks/tools.py:1-234`), the second of two lines after the layout diagram; it is the Sources of the removed intro "The repository has three main areas that the context shows directly:" (#3) or of nothing. `:130` Sources (`goals/tools.py:1-253`) on the navigation sentence. Cut tail: see Task 3.

### configuration.md (n 31: C 27 / W 0 / V 4)

Removals: 7 meta units (#34-#40, see Task 3). The page is shorter than slice8 (32 units) because the removed meta sentences took no facts with them; the facts are in the table and the `Settings` list.

V: `:24` "The page is linked to [Key Flows] …" (navigation); `:30` "The default is the literal value in the code." (table intro; its partner "Where the context shows no literal default, the table says so." was removed as #36); `:70` "The context therefore does not describe how the repository is built or deployed." (meta survivor, and "therefore" dangles: meta #38 "The provided text contains no build files and no README." was removed before it) and "The only deployment-related metadata is the module descriptors…" (claim about the context, not the code; unverifiable).

Checked and correct: all 17 table rows (`dependencies.py:18,20`, `routes.py:67,176-178`, `deletion_routes.py:31,33`, `tasks/erasure.py:12`, `goals/erasure.py:12,14`, `goals/public.py:114-115`, `goals/descriptor.py:16,39`, `tasks/descriptor.py:12,14`); `ERASURE_TABLES` per module; the five `Settings` reads: `public_origin` (`dependencies.py:49-51`), `secure_cookies` (`deletion_routes.py:50`), `session_idle_hours` via `getattr` (`dependencies.py:123-125`), `multi_workspace_enabled` (`goals/tools.py:67`, `dependencies.py:137`), Google client id/secret (`google.py:11-25`); "read at runtime" (`:76`).

Fixed vs slice8: configuration `:28` (dangling "It also covers…" and raw `[C1][C2][C3]` labels), `:55` (meta in a table cell "the default is not in the context") and `:79` ("The first … / The second …" dangling) are all gone. `public_origin` and `secure_cookies` survive as bullets in a list with its own intro (`:58`), so the facts the ordinals carried are kept. The meta-cell row now reads "Built from the goals `ERASURE_TABLES`; no literal default" (true). No `[C…]` label on the page.

Broken text: `:70` ("therefore"). `## Environments` keeps one true sentence (`:76`) after #39 and #40 were removed.

### component--apps-web-modules-account.md (n 74: C 67 / W 3 / V 4)

Removals: 3 meta units (#22-#24).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :27 and :72 | "The component calls four backend HTTP endpoints under `/api/v1`." (twice) | The module calls ten: the four in the page's own list plus `GET …/deletion-preview` (`account-deletion.tsx:146`), `GET …/deletion-status` (`deletion-api.ts:18`), `GET …/google/status` (`google-link.tsx:110`), `POST …/reauthenticate` (`:113`, `:128`), `POST …/google/start` (`:118`), `POST …/google/unlink` (`:133`). Slice7 W account:58, slice8 W account:57; now stated twice. The count rewrite is gone, so this is the writer's own number (from the four consumer pairs it was given). |
| :126 | "The guard exits silently and does not raise an error, so a stale reload is simply skipped." (about the `!latest` guard of `discardAndReload` and `retryLoad`) | Under `!latest` both functions call `setReloadError(true)` before `return` (`preferences-dialog.tsx:641-644`, `:664-667`), so the user sees a reload error: not silent, and not a stale-attempt skip. The silent skip of a stale attempt is a *different* guard, `if (!isReloadCurrent(attempt)) return;` (`:639`, `:662`). The guard-exit wording (Y9 item 3) now says "exits silently" for a bare `return`, but the guard fact misses the statement before the `return`. Slice8 had this as V ("returns without an error"); the new wording makes it wrong. |

V: `:74` "The `AccountDeletionIntro` component sends a `GET` request to `/api/v1/exports/json`. This is an outbound call from the account-deletion screen." (a download link, `<a href="/api/v1/exports/json" download=…>`, `account-deletion.tsx:52`; the browser fetches it on click, the component sends nothing; as slice8); `:94` "The file does not show how the view model is created, so the source of the server data is outside this excerpt." (meta survivor: "The file does not show" is not a pattern; the view model is built in the same file, `google-link.tsx:100-140`); `:126` "When the guard matches, both functions execute a plain `return`." (true of the last statement, hides `setReloadError(true)`; as slice8).

Checked and correct (examples): bullets (preferences fields; `useChangePassword` flags `change-password-dialog.tsx:27-75`; Google redirect via `assignAuthorizationUrl(authorization_url)` `google-link.tsx:124`; deletion controller and typed `DELETE` gate `account-deletion.tsx:138-196`, `:158`; status page `deletion-status.tsx:35-115`; `UserMenu` items `user-menu.tsx:121-131`; appearance, skin, accent pickers); `deletion-api.ts` two functions and the receipt fallback; `skin-picker.css`; `index.ts` seven re-exports; the three endpoint paragraphs (`deletion-api.ts:32-40`, `change-password-dialog.tsx:39`, `preferences-dialog.tsx:408`); `GoogleLinkControls` render logic (`google-link.tsx:53-97`); `maxLength` 128 and 80; 12-char rule twice (`:71`, `:73`); `password.mismatch`; `readAccountDeletionStatus` throw (`deletion-api.ts:19`); status alert, 404 `noReceipt`, retry until `succeeded` (`deletion-status.tsx:66-85`).

Fixed vs slice8: the slice8 V `:27` ("`deletion-api.ts`, which is how this feature reaches the backend") is now a neutral description of `deletion-api.ts` (C), and `:90` ("The text does not describe where `password`… are stored") is gone. Not fixed: the endpoint count (W twice), the export link (V), the `!latest` guard (V → W).

Broken text: `:28` Sources has no line range (`deletion-api.ts` only) and sits under the count sentence. `:76` carries the cites of all four endpoint paragraphs after the first one, and `:78` repeats `account-deletion.tsx:52`. `:96`, `:98`, `:100`: the same Sources line three times for one paragraph; the three paragraphs `:102-106` after them have none. `:120`/`:121` and `:127`/`:128`: one Sources line per cite.

### component--apps-web-modules-goals.md (n 73: C 61 / W 1 / V 11)

Removals: 1 meta unit (#25). Citation check problem: `goal-form.tsx:171` (names `GoalFields`, `GoalForm`, `progress` not on that line; the line holds the title `required maxLength={500}`, the progress check is at `:220-222`).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :109 | "These writes are issued directly from the component code, and the component then refreshes its goal view through `refreshCurrentGoal` and `getGoal`." | After a write the view is updated from the cache, not by `refreshCurrentGoal`: delete invalidates `goals`/`tasks`/`task`, removes `['goal', id]` and closes (`goal-detail.tsx:290-299`); the milestone save stores the saved goal with `setQueryData` and adopts its revision (`:307-312`); the form save does `setQueryData(['goal', saved.id], saved)` (`goal-form.tsx:289-293`). `refreshCurrentGoal` is the user's reload in conflict review (`goal-detail.tsx:355-366`, `goal-form.tsx:375-387`). The docstring `goal-detail.tsx:270-272` says so. New. |

V: `:23` "…reviewing and accepting AI-proposed goal plans" (unverified "AI", as slice7/8); `:27` "The barrel file … is the single public entry point, so other modules can import …" (near-copy of `:64`; word sets differ, so the Jaccard rule did not take it); `:31` three navigation sentences; `:52` "Reviews AI-proposed goal plans" (AI unverified); `:70` "The summaries available for this component do not name any function symbols, so no further functions are listed here." (meta survivor); `:90` "The context records no other dependencies for this module …" (meta, and false: `types.ts:3` imports `Task`, `TaskStatus` from `@/modules/tasks`, `api.ts:1` imports `@/core/api`); `:100` "Goal state is read from the server and not cached as a separate client store in these references." (meta "in these references"; the reads go through React Query caches keyed `['goal', id]`); `:121` "The same form marks the title as required in the UI in `GoalForm` (`goal-form.tsx:401`)" (`:401` is the submit guard `if (canSave && !mutation.isPending && title.trim())`; the `required` attribute is in `GoalFields`, `:171`); `:129` "AI-proposed plans are checked before they are accepted." (AI unverified).

Checked and correct (examples): barrel and `public-api.ts`; bullets (keyword filters `goal-list.tsx:158-167`; milestone draft editor `goal-form.tsx:24-93`; `useGoalWriteMutations` delete + milestone update with 409 flags `goal-detail.tsx:270-312`; admin viewers do not get the delete dialog `:466`, `:558`; `asciiProgressBar` 10 cells `goal-progress-bar.ts`); `goal-skin.css`; six endpoints and table; `types.ts` declarations; read table (`proposal-review.tsx:358`, `:371`, `goal-detail.tsx:328`, `:360`); write calls (`goal-detail.tsx:289`, `:307`, `goal-form.tsx:277`, `:287`); `CurrentGoalReview` (`goal-current-review.tsx:1-31`); title/progress/milestone limits (`goal-form.tsx:55`, `:85`, `:87`, `:171`, `:220-222`, `:392`); `proposalDeadlinesAreValid` (`proposal-review.tsx:305-307`); three `refreshCurrentGoal` variants, the goal-form one returns early with no `goal` (`goal-form.tsx:375-376`); `AcceptError`, `GoalReadStatus`.

Fixed vs slice8: web goals `:38` V ("single goals through `fetchGoalsByIds`") is gone; the table rows with "(none recorded)" (slice8 `:103-104`) are gone (writes now in prose with callers). The slice8 near-duplicate bullet `:34` is gone. The meta "This page covers the web goals feature …" is gone. Not fixed: "AI-proposed" (4 sites on this page).

Broken text: `:25`, `:29`, `:33` cite the same `index.ts:1-6` for three paragraphs (the third is navigation). The bullet list is split by Sources lines (`:40`, `:44`, `:48`, `:50`, `:54`, `:58`); `:50` is a second line for the `:46` bullet and carries `goal-progress-bar.ts`, which belongs to `:60`; `:60` has no Sources line. `:71` Sources on the meta sentence `:70`.

### component--apps-web-modules-tasks.md (n 64: C 58 / W 1 / V 5)

Removals: #26 (meta), #27 (meta), #28-#29 (citation `[Responsibilities:1-8]()`), #30 (identifier, false: see Task 3).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :131 | "Otherwise it uses the same `ownerFailureKey` fallback as the read path." | The delete panel falls back to `task.deleteFailed` (`task-detail.tsx:180`); the read path falls back to `task.readFailed` (`:126`). New. |

V: `:27` "It works alongside the goal management flows and the task and goal reconciliation features documented in the related pages." (navigation); `:60` second sentence (near-copy of `:23`: "re-exports … `TaskDetail`, `TaskForm`, and `TaskList` … other modules import from this file only"); `:98` "Both sides track changes with `revision`, which starts at 1." (the client type has no default; only `models.py` `server_default="1"`); `:102` "It re-exports the API client functions and task types" (it re-exports only `fetchTasks`, `getTask` and three types, `public-api.ts:3-4`; `createTask`, `updateTask`, `deleteTask`, `fetchTasksByIds` are not in it); `:112` "These are the rules in the form layer:" (table intro).

Checked and correct (examples): purpose and index/public-api (`index.ts:1-5`); 8 responsibility bullets (keyword/exclude filter `task-list.tsx:62-67`; 409 reload `:344-363`; admin read-only `task-detail.tsx:326`, `:378`, `:405`; offset check and expected revision `task-form.tsx:213`, `:287`; delete intent `task-detail.tsx:25`, `:282`; 100-ID cap `api.ts:39`; `dueLabel` `due-label.ts:18-38`); `fetchTasks` (`api.ts:21-30`); five-endpoint table; `Task` type (`types.ts:9-23`); backend columns and defaults, `deleted_at` tombstone (`models.py:26-34`, `:83-105`); `handleSubmit` early return (`task-form.tsx:286-287`); constraint table (`:54`, `:58`, `:287`); `refreshCurrentTask` in form and detail (`task-form.tsx:268-281`, `task-detail.tsx:310-323`); `TaskReadStatus` (`:115-134`).

Fixed vs slice8: the slice8 W `:91` ("`handleSubmit` … returns an error") now reads "returns early, without submitting" (correct, `task-form.tsx:287` bare `return`).

Broken text: the 8 Responsibilities bullets are followed by 8 stacked Sources lines (`:42`-`:56`), one per bullet, with no link between bullet and line. `:29` cites `models.py` for a scope paragraph about related pages. `:72` and `:82` repeat the same `api.ts` cites around the table.

### Index pages (n 10: C 9 / W 0 / V 1)

`index--architecture`, `index--flows`, `index--operations`, `index--overview` (1 line each) and `index--components` (6 lines). One-line link summaries; all match their pages and the source except `index--components` web goals "reviewing and accepting AI-proposed goal plans" (V, AI unverified). Fixed vs slice8: `index--flows` "AI plan acceptance" and `index--overview` "AI-proposed plan acceptance" are gone (slice8 had 3 V here).

## Totals

| Run | n | C | W | V |
|---|---|---|---|---|
| slice9 | 984 | 897 (91.2 %) | 17 (1.7 %), 14 items | 70 (7.1 %) |
| slice8 | 986 | 90.2 % | 16 (1.6 %) | 8.2 % |
| slice7 | 938 | 91.8 % | 21 (2.2 %) | 6.0 % |

Per page: architecture 157/140/2/15; core-auth 147/138/3/6; modules-tasks 119/113/1/5; modules-goals 107/102/1/4; key_flows 130/116/4/10; overview 72/66/1/5; configuration 31/27/0/4; web account 74/67/3/4; web goals 73/61/1/11; web tasks 64/58/1/5; index 10/9/0/1.

Reading: C up 1.0 point and V down 1.1 points against slice8 (fewer meta lines, fewer "(none recorded)" rows, no count rewrites). W is flat (17 vs 16 sites). Of the 14 W items, 6 are slice8 carry-overs, 2 were V in slice8 and are now stated more firmly, and 6 are new statements. None of the Y9 checks (count, raise, trigger, guard, caller, exclusive) fired on this run, so none of the W items was caught.

## Task 2: slice8 W items

| slice8 item | Status | Where in slice9 |
|---|---|---|
| architecture:78 export-preview claim | fixed | gone |
| architecture:152 session storage "private to core/auth … only through public interface" | still wrong | architecture `:40`, `:184` |
| core-auth:135 "six tables" | fixed | now "four tables" |
| core-auth:235 `_google_link_branch` returns None when lock fails | still wrong | core-auth `:215` |
| modules-tasks:180 `_task_goal_locator` throws when goal locator missing | still wrong | modules-tasks `:160` |
| modules-goals:126 `_get` test-only | fixed | gone |
| key_flows:49 | fixed | gone |
| key_flows:69 | fixed | gone |
| key_flows:87 | fixed | gone |
| key_flows:121 goal progress "not stored as a manual value" | still wrong | key_flows `:150` |
| key_flows:136 (a) | fixed | gone |
| key_flows:136 (b) | fixed | gone |
| overview:81 | fixed | gone |
| overview:101 reads go through `GoalService` facade | still wrong | moved to modules-goals `:90` |
| account:57 "four backend HTTP endpoints" | still wrong | account `:27`, `:72` |
| web tasks:91 `handleSubmit` "returns an error" | fixed | web tasks `:108` |

Counts: fixed 10, still wrong 6, removed rightly 0, vague 0. The 10 fixes came from regeneration (the statements are absent or reworded), not from a Y9 removal: no Y9 semantic check fired.

## Task 3: removed units (40)

| # | Page | Check | Verdict | Note |
|---|---|---|---|---|
| 1-3 | overview | meta | right | page/context talk |
| 4-5 | overview | meta | right | left `:52` dangling (list intro gone, "does list configuration constants" gone) |
| 6 | overview | meta | right | table-column note about "the context"; next sentence reads as orphan |
| 7 | architecture | meta | right | left "The divided parts …" (`:28`) without antecedent |
| 8-9 | architecture | meta | right | diagram pointers |
| 10-11 | architecture | duplicate | right | repeats of `:56`-`:60` |
| 12 | architecture | duplicate | right | left "Its …" (`:32`) without antecedent |
| 13 | architecture | label | right | `table:http_endpoints` placeholder |
| 14-15 | architecture | identifier | right | `auth.permission` does not exist in the repo; #14 left "also" (`:44`) dangling |
| 16 | core-auth | meta | right | left "None are documented here." (`:133`) |
| 17-19 | goals, tasks | meta | right | |
| 20 | modules-tasks | duplicate | right | |
| 21 | modules-tasks | verb | right | |
| 22-25 | web account, web goals | meta | right | #24 near-copy of #22 |
| 26 | web tasks | meta | right | true fact ("five HTTP calls under `/api/v1/tasks`"), but the table and `:70` keep it: nothing lost |
| 27 | web tasks | meta | right | |
| 28-29 | web tasks | citation | right | `[Responsibilities:1-8]()` |
| 30 | web tasks | identifier | **wrong** | the row "`dueAt` / pattern / `/(Z\|[+-]\d{2}:\d{2})$/i` / `TaskFields`" is true: `TaskFields` tests that regex and shows the offset hint (`task-form.tsx:108`). Likely the regex text read as an unknown identifier. |
| 31 | key_flows | meta | right | left "As an example …" (`:28`) without its lead |
| 32 | key_flows | meta | right | |
| 33 | key_flows | meta | right | left "They …" (`:171`) without antecedent |
| 34-37 | configuration | meta | right | |
| 38 | configuration | meta | right | left "therefore" (`:70`) dangling |
| 39-40 | configuration | meta | right | |

False removals: **1 of 40** (#30; slice8: 2 of 41). True content lost: only that `TaskFields` also checks the offset (the `handleSubmit` row stays, so the rule itself is still documented). Both slice8 false removals (`TaskCreate.due_at_must_be_aware`, the `validate_entity_references` raise) are back in slice9.

Truncated tails (5): overview "Reconciliation and export of go" is a lost sentence; its content (goal reconciliation and export) is on modules-goals, so nothing is lost from the wiki. The other four (architecture, modules-goals, modules-tasks, key_flows) are Sources lines only; the cites they held are inline or on neighbouring Sources lines. No content lost.

## Task 4: broken text

- Dangling sentences after removals: about 10 (overview `:52`; architecture `:28` "The divided parts", `:32` "Its", `:44` "also"; core-auth `:133` "None are documented here."; key_flows `:28` "As an example", `:171` "They"; configuration `:70` "therefore"; overview after #6). The Y9 pronoun rule does not cover "Its", "None", "As an example" or connectives like "also"/"therefore". Slice8 had about 10.
- Misaligned Sources lines: stacked Sources lines after bullet lists (web tasks `:42`-`:56`, web goals `:40`-`:58` where `:50` belongs to the `:60` bullet that has none); duplicated Sources lines (web goals Error Handling, web tasks `:72`/`:82`, web goals `:25`/`:29`/`:33`); architecture `:249`, `:253`, `:257`, `:261`, `:265` end with a bare `[path:line]` with no link (the truncation cut a cite mid-line).
- Meta leftovers (not caught by the meta check): "The summary lists …", "The file does not show …", "The context records no other dependencies …" (web goals `:90`, also false), "The material names no database …", "The summaries available for this component do not name any function symbols …" (web goals `:70`), "… in these references" (web goals `:100`).
- Near-duplicates left: architecture `:184` repeats `:40` (paragraph level, also W); web goals `:27` vs `:64`; web tasks `:60` vs `:23`; "Mutating calls add CSRF headers." twice (5 words, below the 8-word floor).
- "AI-proposed" wording: 4 sites on web goals, 1 on `index--components`, architecture `:142` "AI-generated" (source says "owner-prepared proposal").

## Task 5: remaining W by cause

| Cause | Items (sites) | Rule | Sound? |
|---|---|---|---|
| Exclusivity claim on a path-form module ("private to `core/auth` … only through its public interface") | arch `:40`, `:184` (2) | Run the Y9 exclusive check also when the module is named as a path (`core/auth`) and the target is a noun ("session storage"): grep imports of `core.auth.<internal>` from outside the package; drop if any (`apps/worker/main.py:31`). | yes |
| Endpoint/call count stated in prose | account `:27`, `:72` (2) | For "calls N (backend) endpoints", count distinct `apiRequest`/`fetch` URL literals in the component's files; drop the sentence on mismatch (drop, do not rewrite). | yes |
| Facade or function named as the path when it has no caller there | goals `:90` (`GoalService`, 0 external callers), overview `:76` (`change_password` not called from preferences) (2) | Caller check on prose: "X goes through / uses `F`" is dropped when `F` has no call site in the files of the named subject (registrations count). | yes |
| Negated storage claim ("not stored", "computed, not a manual value") | key_flows `:150` (1) | Drop "not stored / not persisted" sentences when the model of the named entity has a column whose name contains the noun (`manual_progress`). | yes |
| Condition of a raise/return misattributed | core-auth `:215`, modules-tasks `:160`, account `:126` (3) | Y9 raise check keeps a sentence when it cannot read the body; these name prose conditions ("lock fails", "goal locator missing", "silently"). A rule would need to map prose conditions to `if` guards. | no sound rule |
| Order or phase of steps | core-auth `:30`, `:203` (2) | Compare line order of named calls inside one function; works only when the steps are code spans, here they are prose ("auxiliary cleanup", "existing request"). | no sound rule (sound only for code-span steps) |
| Wrong lookup key or flow trigger | key_flows `:28`, `:84` (CSRF rotation "each later request" via `auth_session`), `:92` (Google identity "by email") (3) | Would need to read the query or the route binding behind a prose phrase. | no sound rule |
| Wrong refresh/fallback detail inside a file the page cites | web goals `:109`, web tasks `:131` (2) | Named symbols exist and are called in the cited files; the error is in what they do. | no sound rule |

Sound rules cover 7 of 17 W sites (4 rules). The other 10 sites are semantic paraphrase errors with no reliable code test.

## Task 6: verdict

**No** — the wiki still needs more code rules. W is flat at 1.7 % (17 sites, 14 items) against 1.6 % in slice8, and none of the Y9 semantic checks fired on this run, so the 6 slice8 carry-overs passed through unchanged. Four sound, cheap rules (exclusive check on path-form module names, drop-on-mismatch endpoint count, prose caller check for zero-caller facades and wrong-file functions, negated-storage check against model columns) would remove 7 of the 17 W sites, and an extended dangling-lead rule ("Its", "None", "As an example", leading "also"/"therefore") would clean about 10 broken sentences. After those, the remaining W (about 1 %) is prose paraphrase with no sound code rule; that part needs prompt or review work, not more checks.
