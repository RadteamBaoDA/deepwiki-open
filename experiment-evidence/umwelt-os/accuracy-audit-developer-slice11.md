# Accuracy audit, developer pages slice11 (design wiki, after wave Y11)

Source of truth: clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c` (HEAD; working tree has the same 3 modified scripts outside the slice; not used).
Pages: `slice11-design_pages/` (15 pages, model `claude-haiku-5-5`, engine v2, comprehensive, partial run, D-41 as slice10). Pre-check text: `pre_check_pages` of `slice11-design_run_report.json` (dumped to scratch for diffing).
Method: as `accuracy-audit-developer-slice10.md`. Unit = one sentence, table row or Mermaid edge. Headings, code blocks, file lists and Sources lines are not units. C correct, W wrong (contradicted by source), V vague or unverifiable (meta, navigation, table intros, near-duplicates, broken text, "AI-proposed"). Counts by hand, about ±5 %. A wrong sentence repeated is W at each site, listed once as an item.
Audit date: 2026-12-11. Read only. No `.env` read. No page, repo or code changed. This file is the only output; written page by page.

Run facts (from `slice11-design_run_report.json`, `slice11-design_citations.json`): 15 pages; `removed_units_total` 88 (sources-merge 37, meta 29, label 5, identifier 5, duplicate 4, sources 4, dangling 1, verb 1, count 1, tidy 1; no call_pair, guard, stored, exclusive, way, raise, caller unit); `rewritten_units` empty; `truncated_tails` 5 (overview 2, modules-goals 1, key_flows 2); issues `tail_cut` overview ×2, modules-goals, key_flows ×2, `no_citation_section` architecture Purpose and Scope, configuration Build and Deployment. Citations (checker): 799, file 100 %, range 100 %, names 68/83 (15 problems). `citations_final` 653/653 grounded.

Line numbers are lines in `slice11-design_pages/<page>.md`.

## Task 1: page-by-page scoring

### overview.md (n 49: C 41 / W 1 / V 7)

Removals: 4 label, 4 meta (#5-#8 right; #9 is a Sources line, see Task 3), 1 duplicate (#10 right, twin at `:57`), 1 identifier (#11 right, see Task 3), 3 sources-merge. Tail cuts 2. Much shorter than slice10 (89 units): no layout diagram, no deletion diagram, no goal/task endpoint paragraphs, no export paragraph.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :31 | "The repository has three top-level areas." (then a 3-row table `core/`, `modules/`, `apps/web/`) | The root holds `apps/`, `core/`, `modules/`, `docs/`, `docker/`, `infrastructure/`, `scripts/`, `specs/`, `tests/` plus 10 compose files, `Makefile`, `alembic.ini`, `pyproject.toml` (clone root listing). New. The pre-check text went on "The context shows their contents but not a complete folder list." (meta #6, removed), which was the hedge; with the hedge gone the count reads as a fact about the repo. Model wording; no check counts folders. |

V: `:21` "Users can review and accept AI-proposed goal plans." (AI unverified, as slice7-10); `:25` page-organization sentence (meta; carries a Sources line of three whole-file cites, see below); `:36` table row `modules/` "… and agent tools in `tools.py` (goals)" (`modules/tasks/tools.py` exists too; the "(goals)" scope is wrong-narrow, read as vague); `:43` table intro; `:57` "Detailed flow pages are linked from the [Architecture](architecture) page." (navigation; the Architecture page has no link to `key_flows`); `:88` "The helpers that handle deletion requests are in the range below." (dangling: its own Sources line `deletion_routes.py:84-133` was merged up into `:82`, see broken text); `:102` navigation.

Checked and correct (examples): purpose sentences 1, 3, 4; `core/` and `apps/web/` rows; 5 config rows (`dependencies.py:18`, `:20`; `deletion_routes.py:31`, `:33`; `routes.py:67`); `/api/v1` + one scheduled job (`apps/worker/main.py:529` `CronSpec(recover_account_deletions, 30, run_at_startup=True)`, so "every thirty seconds" is right); owner bootstrap/login/csrf routes (`routes.py:234`, `:241`, `:294`, `:286`); Google start/callback/status/unlink; session and password routes; `ChangePasswordDialog` `submit` (`change-password-dialog.tsx:82`, `:98`); deletion preview/accept/status; `AccountDeletionDialog` retry (`account-deletion.tsx:61`, `:92` `preview.refetch()`); FastAPI `HTTPException` 401/403; HKDF (`dependencies.py:25-34`), session middleware secret (`:37-41`), `_hash`, `_csrf_signature`; `deletion_routes.py` symbols; `account_deletion_status` docstring "using only receipt authority, including after session revocation", `no-store`, 404 `deletion_receipt_unavailable`, cookie set on each read with lifetime from `expires_at`, `httponly=True` (`deletion_routes.py:36-50`, `:136-156`); `csrf`; goals `_call` mapping (`modules/goals/routes.py:38-59`); `_current_entity_projection` (`public.py:355-380`); `_to_task_read` (`tasks/public.py:279-281`).

Fixed vs slice10: the glued capability names (`:24` "goalstasksproposal reviewsign-inaccount deletion") are gone: the pre-check `[C1]…[C6]` labels were deleted (label #1-#4) and nothing was written in their place. The Purpose section now has a Sources line (six whole-file cites; slice10 had none). The two "supplied context" meta survivors are gone (#5, #7). The false diagram edge `routes.py --> deletion_worker.py` is gone with the diagram. The bare "Sources:" label of Technology Stack (slice10 `:126`) is gone; the section keeps its inline cites. The false removals #4, #5, #6 (task props, deletion call order) do not recur: those sentences are not in this run's text.

Broken text: `:88` dangling "in the range below" (merge #12 moved its Sources line up two paragraphs into `:82`; a merged line placed **before** its paragraph, the mirror of the slice10 4e shape). `:68` (deletion paragraph) has no Sources line: it was cut tail 1. The configuration table lost its `_LOGIN_FREE_FAILURES` row (cut tail 2; the three `_LOGIN_*` values are on configuration). `:25` (a meta sentence) carries three whole-file cites (`account-deletion.tsx`, `goals/routes.py`, `tasks/routes.py`) where the pre-check line held section anchors (`[Repository Layout]()` …): cite text that matches no claim. `:75-77` three blank lines where the Technology Stack Sources line (#9) and the `apps/web/modules` sentence (#11) were removed (cosmetic).

### architecture.md (n 156: C 146 / W 2 / V 8)

Removals: 6 meta (#15-#19, #33), 2 duplicate (#20, #21), 1 label (#22), 1 identifier (#23), 6 sources-merge, 3 sources (#30-#32). No tail cut. No citation of the pre-check text is missing from the final page (script check: every `path:range` of `pre_check_pages` is on the page).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :157 | "Each feature module and the core auth layer define their own SQLAlchemy models, and the private models are not exposed outside their owners." | True for `Goal` and `Task` (only their own module and the migrations import them), false for the auth layer: `core.auth.models` (`AuthSession`, `Owner`) is imported by 25 files outside `core/auth`, e.g. `apps/worker/main.py:31`, `core/system/routes.py:10`, `core/workspaces/routes.py:26`, `core/workspaces/erasure.py:11`, `modules/tasks/public.py:25` (`Owner`, inside the snapshot), `modules/settings/_settings/preferences.py:15`. Same item family as slice10 architecture `:173`. The Purpose copy of this sentence was removed as duplicate #21; this copy is the one kept. |
| :173 | "Session persistence is private to the auth module." | As slice10 `:173` (carry-over, now in its fourth run): `AuthSession` is imported and queried directly by `apps/worker/main.py:31`, `core/system/routes.py:10`, `core/workspaces/routes.py:26`, `modules/chat/routes.py:16` and 17 more route files. All importers are outside the snapshot, so the exclusive check keeps it (D-41). The next sentence ("Callers use `revalidate_account_session`, which checks …", `core/auth/public.py:129-156`) is a true description of that function; scored C. |

V: `:25` "The source material does not name a specific architectural pattern." (meta; "source material does not name" is not in the Y11 patterns); `:36` "Refer to it for the overall layout." (dangling "it": meta #17 removed its subject sentence "The component diagram on this page (generated) shows …" and meta #18 the clause "it is not repeated here"; the chain did not run on a meta clause removal); `:77` "`AccountDeletionIntro` reads `/api/v1/exports/json`." (a download link, `account-deletion.tsx:52`; as slice10 account `:58`; the table row is C); `:115` "`accept_plan` accepts an AI-proposed plan" (AI unverified); `:181` "`refreshCurrentGoal` reloads it after an update" (it reloads the captured goal for conflict review, `proposal-review.tsx:365-377`; as slice10 key_flows `:60`); `:199` "Agent tools are gated by configuration rather than a route guard." (the gate is the `tasks.write` permission on the tool definition, `tasks/tools.py:162`; as slice8-10); `:203` "the edit form and the delete dialog are guarded for non-admin viewers" (the slice9 V wording is back; slice10 had the right "so that only non-admin viewers reach them"); `:207` "The `multi_workspace_enabled` flag is carried in `scope` and passed to every helper." (it is a separate keyword argument next to `scope`, `tasks/public.py:569-575`; the slice9 V is back).

Checked and correct (examples): purpose sentences 1-2 and `:28`; `:31` "isolated … at the data layer" (true for the three backend parts in scope: goals and tasks reach each other only through `public` facades); tasks facade and `delete_goal` → `tasks.detach_goal_tasks`; goal acceptance through `create_task_in_uow` (`goals/public.py:965`); `apiRequest` and CSRF headers (`goals/api.ts:1`, `:13`, `:44`); the 4 diagram edges (web goals → web tasks: `goals/types.ts:3` imports `@/modules/tasks`; tasks → core/auth: `tasks/public.py:25` imports `Owner`; goals ↔ tasks facades); the 6 goals client and 5 tasks client calls; `useChangePassword` (`change-password-dialog.tsx:27`, `:39`), `usePreferencesSave` PUT (`preferences-dialog.tsx:393`, `:408`) and the 4-row consumer table; `dependencies.py` reads `request.app.state.settings`, `session_idle_hours`, `multi_workspace_enabled` (`:123-137`); `get_active_account` (`public.py:57-109`, docstring "Account 1 retains legacy login. Every other account requires the explicit rollout flag"); `reconcile_task_milestone`; all endpoint paragraphs and the 29 table rows; `Goal` table, JSONB, check and unique constraints (`goals/models.py:81`); `create_goal` task-link and 100-reference guards (`public.py:548-551`); `update_goal` revision rules; `accepted_proposals` entry fields and replay (`public.py:1054-1101`), sorted entity lock "could otherwise deadlock" (`:1070-1072`); `Task` docstring and status check (`tasks/models.py:26-40`); `list_tasks`; auth models and constraints (`core/auth/models.py:28-48`); `revalidate_account_session` checks; `AccountDeletionOperation` `status`/`next_attempt_at`/`expires_at` (`deletion_models.py:35-46`); sweep docstring "startup/every thirty seconds", `limit(4)`, failures retain status, succeeded purge after `expires_at` (`deletion_worker.py:166-202`); the 8 erasure stages in order (`deletion_cleanup.py:181-240`); route guards (as slice10); `register_task_tools.add` with `tasks.write` (`tools.py:135-165`); task-list checkbox (`task-list.tsx:184`); `update_task` scope, lock order comment "goal locks, then the task row, then sorted entity-owner fences" (`tasks/public.py:622`), `commit_with_replay`; the four update rules (`:614`, `:627`, `:628-629`, `require_active_goal_link` `:618`); config values and erasure settings (`erasure_order` 60, tasks descriptor `1.0.0`).

Fixed vs slice10: the raw labels in prose and in the merged Sources line (`[C1]`, `[C2][C3]`, `[E1][E2]`, `[E4][E5]`, `[C3]()`, `[E5]()`) are gone (0 on the page). "the generated," (label #14 cut) is gone: the whole sentence was meta (#33) and went; #22 logged the label span. "This section groups the same endpoints …" is gone (#19). "Helpers in the same file" (dangling after the false call_pair #17) is gone: the owner-bootstrap sentence #17 is not in this text and no call_pair fired. The 5 dangling or broken sites of slice10 on this page are down to 1 (`:36`). The tools Sources line no longer sits after the web-client paragraph.

Broken text: `:36` dangling "Refer to it". The Purpose section has no Sources line (`no_citation_section:Purpose and Scope`): the pre-check lines were section-anchor cites (`Sources: [Components]`, `[Dependencies]`, `[Data and Persistence], [Cross-cutting Concerns]`) and went; the repair answer then wrote three cite-only lines in `[path](path)` form (descriptor, `api.ts` and `models.py` whole-file cites, removed as `sources` #30-#32), so Purpose ends with none. Merge #29 moved `tasks/public.py:569-665` from after the validation paragraph `:211` up into the route-role line `:197`: `:211` has no Sources line and `:197` cites the `update_task` body for route roles (a merged line placed **before** its paragraph). `:26-33` doubled blank lines where removed sentences stood. The component diagram labels say `apps/web/modules/…` (no `src`), the same wrong path that the identifier check removed from prose four times (#11, #23, #34, #36); the diagram is generated, so the check does not see it.

### component--core-auth.md (n 120: C 116 / W 1 / V 3)

Removals: 1 identifier (#34, right), 1 dangling (#35, **false**, see Task 3). No meta, no merge, no tail cut. The pre-check and final texts differ only in `:34` (the two removed sentences).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :183 | "`_google_link_branch` … returns `None` and rolls back the session when … the owner cannot be locked, …" | `routes.py:954-957` returns `None` only when `_lock_owner` finds no owner row (`owner is None`); a busy lock raises 409 inside `_lock_owner` through `_raise_if_owner_lock_busy` (`:433-470`), and `_lock_auth_session` raises 401/409. Carry-over (slice8 :235, slice9 :215, slice10 :189), now prose again. The other four `None` conditions and the docstring facts ("malformed owner id which has no open locks", mailbox evidence only when emails match, `_require_recent_reauthentication` may raise) are right. |

V: `:75` "The excerpt contains no symbols." (meta; "excerpt" is not a pattern); `:115` table intro; `:130` table row "Finalization (`finalize_account_erasure`) | … deletes `Owner`" (account 1 is kept as a sanitized tombstone, `deletion_worker.py:42-49`; as slice9 `:160`, slice10 `:164`).

Checked and correct (examples): purpose and the `core/auth`-beside-modules sentences; the 6 responsibility bullets (invitation enrollment `routes.py:708-748`; `_issue_auth_session` `:800`; `_lock_owner_session` "rechecking … current CSRF" `:496-512`; five-minute reauthentication; Redis throttle); key-file paragraphs (`deletion_auxiliary.py`; `models.py` constraints `:28-48`; `recover_bootstrap_account_in_uow` docstring "Stage a fresh private workspace/password for an erased account 1 … Require the exact finalizer tombstone" `recovery.py:16-26`; `deletion_models.py` "retain only status afterward"; `google_schemas.py` 4 classes incl. `ReauthenticateRequest`; `_table_owner`; sweep; `authenticated_session_ref`); 18-row route table; dependency paragraph (`_current_session` docstring "only a complete active bootstrap session for unconverted legacy auth paths" `dependencies.py:93-106`, `is_instance_operator`, `derive_key`, `csrf_signing_secret`); entity paragraph (every field matches `core/auth/models.py:51-100`, `deletion_models.py:31-46`); 11 of 12 state-change rows (`_login_verify` `:335-417` adds `AuthSession` and reads `Owner`; `accept_account_deletion` adds the operation, sets `disabled`, deletes sessions `deletion_routes.py:117-128`; per-table commit `deletion_cleanup.py:115-151` "one session and commit per table"; `_google_link_branch` `session.delete(auth)` `:991`); Redis counters 120 s, `_login_precheck` TTL; erasure stage diagram (7 edges, `deletion_cleanup.py:181-240`); guard table (13 rows: `_allow_attempt` 5/20 `routes.py:168-173`, `_current_session` non-operator raise `:104-105`, `_valid_csrf` early returns `:65-74`, `accept_account_deletion` receipt/password/blocker/existing cases `deletion_routes.py:100-116`, worker checkpoints); `normalize_account_email` (`public.py:22-38`) and `account_id_for_email` (`:283-287`); `_consume_google_state` 2 s, 503 text, 256-char bound, malformed JSON → `None` (`routes.py:996-1015`).

Fixed vs slice10: core-auth `:34`/`:93` W ("Each route handler delegates to the auth services") is gone (not in this text). `:201` W ("Session guards raise in three cases") is gone; the guard table now lists the raise sites per function. The slice10 V `:197` ("`_valid_csrf` does not raise") is now "The CSRF guards in `_valid_csrf` exit by returning early" (true of those branches, C). The "layering is described in the component text" meta copy and "Each module exposes a public facade and barrels" are gone. The "and" inside a Sources line (slice10 `:65`) is gone. The route table and the dependency paragraph each have their own Sources line again (slice10 merged them into `:139`).

Broken text: `:32` and `:36` cite `deletion_auxiliary.py:1-109` for the purpose and the module-structure paragraphs (cite text that does not support the claim; the same in the pre-check text, so a writer choice, not a check effect). Nothing dangling.

### component--modules-tasks.md (n 130: C 124 / W 2 / V 4)

Removals: 1 verb (#49, right), 8 sources-merge (all cites kept, each merged line stays after its own paragraph). No meta, no identifier, no tail cut.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :21 | "… with its matching web UI under `apps/web/modules/tasks`." | The path is `apps/web/src/modules/tasks` (`apps/web/modules` does not exist). The identifier check removed four sentences with the bare `apps/web/modules` path (#11, #23, #34, #36) but not this one, whose span has a fourth segment. New. |
| :162 | "`_task_goal_locator` raises when the locator is missing and no matching goal exists." | It raises `TaskMissing` when the goal locator is `None` **and no live task** with that id exists in the workspace (`modules/tasks/public.py:525-545`, docstring "raises ``TaskMissing`` when no live task exists in the workspace"). No goal lookup happens. This is the slice9 W (modules-tasks `:160`, "refers to a goal that no longer exists") back in a new wording; slice10 had it right. `:131` on the same page states it correctly ("checks that a live task exists … raises `TaskMissing` when it does not"). |

V: `:103` "The model declares associations to the owner, goals, and workspaces." (foreign keys only, `models.py:61-75`; as slice7-10); `:139` table intro; `:143` row "`create_task_in_uow` | read, create | `session.scalar` check, then `session.add(task)`" (the read runs only with an `idempotency_key`, `public.py:409-426`; as slice9-10); `:156` "`TaskUpdate` also rejects `due_date` and `due_at` set together, and rejects an oversized or duplicated `entity_ids` list." (repeats the first sentence of the same paragraph: near-duplicate).

Checked and correct (examples): purpose sentences 1-4 (lazy `register_task_tools` re-export `public.py:62-87`); 8 responsibility bullets (schemas `:34-41`, `:67-82`, `TaskFilter.due_filters_must_be_aware` `:162-168`; `_call` → 404/409/422; export fences; `update_task`/`delete_task` call `reconcile_task_milestone` `:646`, `:837`; tools `_list`, `_create`, `_update`, `_complete`, `_delete` `tools.py:42-116`; seed); key-file paragraphs (`_task_export_scope` `:132`, `TaskService` `:997`, `list_due_within` used by `modules/automations/producers.py:289`; `_current_entity_projection`; seed; `erasure.py` registers `models` and `ERASURE_TABLES`; `__init__.py` one line); 5-row route table; descriptor events declared only; `detach_goal_tasks`; `_admit` docstring (`task workspace`, admin viewers read-only, "before task/goal locks", "the caller owns the transaction and lock ordering"); columns; web type; schemas no I/O; `create_task`; **`validate_entity_references_for_write` "delegates to the knowledge entities module"** (`public.py:340-365`; the fact slice10 lost as false removal #38 is back, without the dotted name); soft delete and filters; `list_tasks` order, `limit + 1`, IANA zone; `_task_goal_locator` at `:131`; seed; 4 of 5 data-effect rows; schema bounds (title 1-500, description 10000, entity ids ≤100 unique, `TaskUpdate` clear rules and mutation-field rule `schemas.py:18-82`); revision guards incl. link-moved `stale_revision` and `revision_exhausted` (`:548-566`); `delete_task` goal-less missing-task raise (`:795-802`); `create_task_in_uow` idempotency guards and `task_id_conflict` (`:410-426`); bounded lookups (`:869-870`, `:916-917`); export raises and returned statuses; `_admit_seed`; `_call`, `list_tasks` 422, `ZoneInfo` → `ValueError` (`:744-747`).

Fixed vs slice10: false removal #38 does not recur and the delegation fact is on the page; the dangling "It locks …" is gone. The meta V "described in the sections that follow" and "not described further here" are gone; "a types-only entry point" is gone. The slice10 V `_call` "re-raises" and "`list_tasks` … into the same re-raise path" are now right (404/409/422; "converts a `ValidationError` … into a request error"). The soft-delete Sources line no longer carries the data-effect table's cites.

Broken text: `:57` cites `public.py:142-208` and `:211-262` (the export functions) for the `_to_task_read`/`TaskService`/`list_due_within` paragraph (misaligned; the same in the pre-check text, and the removed verb sentence #49 is not what it cited).

### component--modules-goals.md (n 115: C 101 / W 4 / V 10)

Removals: 1 identifier (#36, right), 12 sources-merge. Tail cut 1: the last paragraph (`:172`) lost its Sources line ("Sources: [modules/goals/public.py").

W:
| Line | Statement | Source evidence |
|---|---|---|
| :24, :49 | ":24 The main implementation is in `modules/goals/public.py`, which holds the `GoalService` class and the route, export, and agent tool registration code." / ":49 It also contains … the `/api/v1/goals` REST routes, `register_goal_tools` for agent tools, and `ensure_demo_goals`." | `public.py` has no router: the routes are in `modules/goals/routes.py`. It holds `GoalService` (`:1126`), the export path and `GoalConflict` (`:282`), and only re-exports `ensure_demo_goals` (`:54-56`) and, lazily, `register_goal_tools` from `tools.py` (`:60-76`). New. One item, two sites. |
| :92 and `:104` (diagram edge) | ":92 Goal rows change through the `GoalService` facade in `modules/goals/public.py` …" / edge `A[REST routes and agent tools] --> B[GoalService facade in public.py]` | Nothing outside its own file uses `GoalService` (`grep` over the clone: one hit, the class at `public.py:1126`). The routes call the module functions through `_call` (`routes.py:62-185`) and the tools call them directly; the page itself says so at `:96` ("each call the matching function in `public.py`"). This is the slice9 W (modules-goals `:90`, "Reads go through the `GoalService` facade") back in a new form; slice10 had it right. One item, two sites. |

V: `:21` "… acceptance of AI-proposed plans …" and `:38` "Accepts AI-proposed plans once …" and `:147` "… since it carries AI-proposed plans" (AI unverified, 3 sites); `:49` "The `Goal` and `AccountErasureOwner` symbols are also listed for this module." (meta, context talk); `:55` "Other lookups and metadata for goal management are grouped in `public.py`, around the export and tool definitions summarized in the module overview." (vague, navigation); `:88` "The model has no relations to other tables." (no ORM `relationship()`, but the table has foreign keys to `owner` and `workspaces`, `goals/models.py:72-90`); `:100` diagram intro; `:137` list intro; `:170` "duplicate or unmatched proposal milestone IDs" (the check rejects IDs already present on the goal, `public.py:930-938`; "unmatched" says the opposite); `:172` "`input` in `validate_export_fences` raises …" (garbled subject).

Checked and correct (examples): purpose sentences 1 and 3; module placement; 5 of 6 responsibility bullets (routes, `_call`, revision fences and `detach_goal_tasks`, approval-gated write tools `tools.py:1`, `:157`, export); `GoalService` covers CRUD (`:1126-1190`); `lock_owned_goal_links` (`:424-450`); schemas and `GoalRead.references_fit_goal_bound`; descriptor; `__init__.py`; 6-row route table; `_admit` docstring (`:88-111`); model columns and defaults, uuid7, constraints; 8 of 9 sentences of the write paragraph (`session.add`, `commit_with_replay`, `session.delete` `:829`, `session.scalar`/`scalars` `:736`, `:770`, `:438`, `list_deadlines_within`, `accept_plan` `:1089`, `reconcile_task_milestone` sets `milestones` and `progress` `:535-536`); tools paragraph; 10 of 11 diagram edges; seed docstring incl. "a durable coordinator receipt prevents this function from running again after hard deletion" (`seed.py:112-115`); schema bounds and validators (`schemas.py:33-58`, `:79-106`, `:131-136`, `:178-207`, `:249-264`); service guards (`create_goal` `:548-551`, `update_goal` `:656-691`, `delete_goal` `:809-820`, `get_goal` `:737-738`, `require_active_goal_link` `:420-421`, lock guards `:400-401`, `:432-433`, `:449-450`, `:497-498`, `:529-534`, plan guards `:1016-1033`, `:1073-1074`, `:867-872`, `_check_plan_bounds` 1000/100/task index `:905-925`); export checks.

Fixed vs slice10: the slice10 V "Pages carry content digests" and the table intro are gone. The write effects are again a paragraph with its own merged Sources line (6 cites, all kept). AI-proposed: 3 sites against 1.

Broken text: `:172` has no Sources line (cut tail 3). Merge moved `public.py:161-279` from the diagram's stacked Sources lines (after `:115`) down to the export paragraph `:125` (a merged line placed **after a later paragraph**, the slice10 4e shape; here the new owner fits the cite better: `:161-279` are `export_page` and `validate_export_fences`). Inline cites at paragraph ends duplicate the Sources line below them (`:88`, `:92`, `:96`, `:119`, `:123`, `:127`); `:92`'s inline cite `public.py:161-279` (export) does not match its write paragraph. Two Error-handling paragraphs carry "Sources:" inline at the end of the prose line (`:133`, `:135`, `:143`, `:145`, `:156`-`:170`): readable, but not a separate line.

### component--apps-web-modules-account.md (n 60: C 55 / W 3 / V 2)

Removals: 1 count (#58, right), 2 sources-merge (#59, #60: two copies of `google-link.tsx:53-97` after `:92` and `:94` removed as duplicates of the `:90` line; no cite lost, but `:92` and `:94` now have no line of their own). No meta, no tail cut.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :27 | "The module sits in the web application under `apps/web/modules/account` …" | The path is `apps/web/src/modules/account`; the next sentence on the same line says so ("Its source files live under `apps/web/src/modules/account`"). Same item as modules-tasks `:21` (wrong `apps/web/modules/…` path). |
| :74 | "`AccountDeletionIntro` sends `GET /api/v1/exports/json` to load the account deletion preview." | `AccountDeletionIntro` renders a download link to the JSON data export (`account-deletion.tsx:42-53`, `<a href="/api/v1/exports/json" download=…>`). The preview is a separate query on `/api/v1/auth/account/deletion-preview` in `useAccountDeletionController` (`:144-146`). Slice8-10 had the "sends a GET" part as V; the added purpose makes it wrong. New. |
| :113 | "In both cases the function exits with a plain `return` and does not raise an error, so the reload action simply stops." (the `!latest` guards of `discardAndReload` and `retryLoad`) | Under `!latest` both call `setReloadError(true)` before `return` (`preferences-dialog.tsx:641-644`, `:664-667`): the user sees a reload error. Carry-over (slice8 V, slice9 W `:126`, slice10 W `:119`), reworded again. Y11 item 6a (`_SILENT_CLAIM`) matches "silent / without an error / nothing is surfaced"; "does not raise an error … simply stops" is outside it, so the guard rule did not fire. |

V: `:72` "It exposes no endpoints, events, or calls of its own in this context." (meta, "in this context"); `:113` "Two stale-state guards in `createReloadActions` check the `!latest` condition." (the stale-state guard is `isReloadCurrent`, `:639`, `:662`; `!latest` is the no-result branch).

Checked and correct (examples): purpose (preferences, password, Google link, deletion and status, appearance, user menu; `PreferencesDialog`); "calls the account REST routes … does not define server-side behavior"; `DELETE` confirmation (`account-deletion.tsx:158`); 7 responsibility bullets (`useChangePassword` three fields `change-password-dialog.tsx:27-31`; Google link redirect to the returned `authorization_url` `google-link.tsx:118-124`; deletion preview, password, confirmation, `acceptAccountDeletion`; status page polling `refetchInterval` and fixed `failure.unknown`/`phase.unknown` keys `deletion-status.tsx:93-112`; appearance/skin/accent; `UserMenu`, `initialsOf` `user-menu.tsx:28`); `deletion-api.ts` paragraph; `skin-picker.css`; `index.ts` seven re-exports; POST/PUT endpoint sentences (`deletion-api.ts:32-40`, `change-password-dialog.tsx:39`, `preferences-dialog.tsx:408`); `GoogleLinkControls` view-model paragraphs (`google-link.tsx:53-97`) and the `password_incorrect`/`apiFailureKey`/`change.failed` chain; 128-char password, 80-char `display_name` (`preferences-dialog.tsx:258`), 12-char rule twice, `password.mismatch`; "`discardAndReload` returns at lines 641-644 …"; `readAccountDeletionStatus` throw; status alert, 404 `noReceipt`, retry unless `succeeded`.

Fixed vs slice10: the Purpose section has Sources lines again (slice10 had none; the 4 whole-file cites `account-deletion.tsx:1-196`, `user-menu.tsx:1-136`, `appearance-control.tsx:1-79`, `change-password-dialog.tsx:1-155` are back on the page in the bullets). The slice10 V "The shared system overview places …" and the navigation sentence are gone. The count W is removed again by the count check (#58). The `!latest` W is still there.

Broken text: `:92` and `:94` have no Sources line (their identical cites were merged into `:90`, which is right; the line now covers three paragraphs). `:28` repeats the whole-file `preferences-dialog.tsx:1-747` cite of `:25` for the module-placement paragraph.

### component--apps-web-modules-goals.md (n 76: C 68 / W 1 / V 7)

Removals: 3 meta (#61 right; #62 **false**, see Task 3; #63 is the removed paragraph's Sources line, its cite `api.ts:13-79` is merged into `:65`), 6 sources-merge (all kept; the 7 per-bullet lines are now one line after the bullet list).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :23 | "It sits in the web app under `apps/web/modules/goals`, and its source files live in `apps/web/src/modules/goals`." | `apps/web/modules` does not exist; the module is `apps/web/src/modules/goals`. Same item as modules-tasks `:21` and account `:27` (the sentence contradicts itself). |

V: `:23` "… and review and accept AI-proposed goal plans" and `:35` "Reviews AI-proposed goal plans …" and `:98` "… the AI proposal review screen" and `:118` "… accepts an AI-proposed plan" (AI unverified, 4 sites); `:43` "The most important file in this area is `apps/web/src/modules/goals/goal-skin.css`." (an 20-line stylesheet called the most important file; unsupported ranking); `:49` "The available context does not name any individual functions or other symbols in these files, so this section lists only the files …" (meta; "available context" is not a pattern; also false next to the symbol-rich sections below); `:98` "The table lists each rule, the symbol that enforces it, and where it lives." (table intro).

Checked and correct (examples): purpose (wrappers `fetchGoals` … `acceptPlan`, no server rules); 7 responsibility bullets (`GoalList` keyword filters and paging `goal-list.tsx:146-210`, `GoalForm` milestone draft editor and conflict handling, `GoalDetail`/`useGoalDetailController`, delete hidden from admin viewers `goal-detail.tsx:466`, `:558`, CSRF on mutating calls `api.ts:48`, `:60`, `asciiProgressBar` 10 cells clamped); `goal-skin.css` rules; barrel `index.ts` (`export * from './public-api'` plus 4 components); 6-row contract table; "does not keep its own persistent store" (React Query cache only) and revision adoption; "Reads of the current goal go through `getGoal`" (scoped to the current goal; slice10's over-narrow "Reads go through `getGoal`" is fixed); 8-row caller table; `CurrentGoalReview` docstring "adopts its revision for the next write" (`goal-current-review.tsx:7-26`); `types.ts`, `public-api.ts` four types (`:3`); 9-row validation table (`goal-form.tsx:55`, `:85`, `:87`, `:171`, `:220-222`, `:392`, `:401`; `proposal-review.tsx:305-307`); the three `refreshCurrentGoal` variants; `AcceptError` (`proposal-review.tsx:99-144`); `GoalReadStatus` (`:282-301`).

Fixed vs slice10: the slice10 V "the React components do not keep their own copy of the goal" and "Reads go through `getGoal`" are now right. The two navigation sentences and the `:26`/`:67` near-duplicate are gone. The misaligned `goal-list.tsx:146-210` cite on the navigation paragraph is gone.

Broken text: `:27` cites `goal-skin.css:1-20` for the two purpose paragraphs (misaligned; same in the pre-check). `:66-68` three blank lines where the meta paragraph (#61, #62) stood. `:65` holds the six per-function cites plus the range `api.ts:13-79` from the removed paragraph (harmless).

### component--apps-web-modules-tasks.md (n 58: C 52 / W 0 / V 6)

Removals: 1 meta (#70, right), 1 duplicate (#71, right: twin at `:41`), 1 identifier (#72, **false**, see Task 3). No merge entry in `removed_units`, but the purpose-intro Sources line moved (see broken text).

W: none.

V: `:26` "The component is the owner-facing task UI in the web app. It lists, views, creates, edits, completes, and deletes tasks, and it talks to the task REST API." (two sentences, near-copy of `:20`); `:49` "The available context names no other key symbols or files for this component." (meta, "available context"; also untrue: the page names a dozen symbols); `:74` "The model declares associations to the owner, goals, and workspaces." (foreign keys only; as slice10 `:88`); `:77` "`public-api.ts` re-exports the API client functions and task types" (only `fetchTasks`, `getTask` and three types, `public-api.ts:3-4`; as slice9-10); `:86` "The `title` and `description` limits and the `dueAt` pattern are the same constraints `handleSubmit` relies on." (`handleSubmit` checks the title and the due-instant offset only, `task-form.tsx:284-289`, not the description; and the `TaskFields` `dueAt` pattern row it points to was removed, #72).

Checked and correct (examples): purpose; 8 responsibility bullets (`TaskViewSelect` `task-list.tsx:104`, `matchesSelectedView`, `matchesKeywords`; `useTaskToggle` 409; admin read-only `TaskSummary` `task-detail.tsx:74`; `TaskForm` revision and offset block; `useTaskDeleteMutation` `:268-299`; **the wrapper list incl. `fetchTasksByIds`** (`api.ts:36-55`; the fact slice10 lost as false removal #60 is back); `dueLabel`/`dayDiff` `due-label.ts:14-31`; `types.ts`); `index.ts` re-exports (`index.ts:1-5`); `fetchTasks` (`api.ts:21-30`); five-endpoint sentence and table; client `Task` type; 6 of 7 server-model sentences; "declares no functions of its own"; `handleSubmit` early return, case-insensitive `/i` (`task-form.tsx:287`); 5-row field table (`:54`, `:58`, `:287`); `TaskReadStatus`, `TaskDeleteError` (`task-detail.tsx:115-134`, `:159-206`); both `refreshCurrentTask`.

Fixed vs slice10: false removal #60 does not recur (`fetchTasksByIds` is on the page, `:33`). The meta "This section does not describe them." and the navigation sentence are gone; `:22`/`:57` barrel near-duplicate is gone (#71). Not fixed: the slice9 false removal #30 shape is back (#72, the `TaskFields` `dueAt` pattern row).

Broken text: `:31` "Sources: […:184-226] and […:284-289]" keeps the word "and" inside a Sources line (the slice10 core-auth `:65` shape on another page). `:22` cites `index.ts` with no range. The purpose-intro Sources line `task-list.tsx:1-434` was moved from after `:26` to after the bullet list (`:37`): a merged line placed after a later block (each bullet keeps its own inline cite, so nothing is unanchored except `:26`).

### key_flows.md (n 124: C 109 / W 1 / V 14)

Removals: 3 meta (#73, #74 right; #75 is the removed purpose paragraph's Sources line `public.py:296-302`, which is still cited at `:31` and `:166`). Tail cuts 2: "Sources: [mod" and the accept-plan Sources line ("Sources: [proposal-review.tsx:160-222] [goals/routes.py:166-167] [goals/public.py:1036] [goals/public.py:942] [core/auth/"). No merge.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :165 | "Goal progress is calculated from milestones rather than entered by hand." | `manual_progress` lets the owner set `progress` directly: `progress = goal.progress if goal.manual_progress else _calculate_progress(milestones)` (`modules/goals/public.py:525`); `Goal.manual_progress` (`goals/models.py:97`); `GoalCreate.progress`/`manual_progress` (`schemas.py:37-38`); `GoalUpdate.patch_has_mutation` "manual_progress cannot be cleared" (`:89`). Carry-over, fifth wording (slice7 :194, slice8 :121, slice9 :150, slice10 :130). The Y11 6b `_NOT_STORED` form is "(derived|computed|calculated) … not (entered|set|…)"; "calculated … **rather than** entered" has no "not", so it passed. The rest of the paragraph (`_calculate_progress` arithmetic, 3 of 4 → 75.0) is right. |

V: `:29` "Each flow is read in the same order: …" (page organization), "The contract table lists representative routes only, so it is not a complete list of entry points." (meta) and the navigation sentence; `:35` "The table lists representative routes from the generated contract table." and "That table has more rows than are shown here, so it is not a complete list." (meta, near-copy of `:29`); `:51` table row label "Accept AI plan" (AI unverified); `:75` "`_login_verify` reads the `Owner` record, checking it through `session.scalar` when the session supports it and through `session.execute` otherwise." (the `hasattr(session, "scalar")` branch is the identifier-less bootstrap path, whose else is `_lock_owner`; `session.execute` is the email path, `routes.py:351-369`; the slice9 "fallback" inversion shape, V there); `:79` "The `auth_session` route reads the `AuthSession` and updates `csrf_hash`." (only when the CSRF cookie is not current, `routes.py:1166-1181`; as slice10 `:80`); `:103` "`finalize_account_erasure` … finally deletes the `Owner`" (account 1 is kept as a tombstone, `deletion_worker.py:42-49`; the page states that correctly at `:183`); diagram edges `B --> C` ("process_account_deletion → recover_account_deletions", the sweep calls the processor, not the reverse) and `B --> D` (label "delete … owner", as `:103`); `:119` "`refreshCurrentGoal` re-reads the goal after changes" (as slice10 `:60`); `:133` list intro; `:177` "`deletion_status` looks up unexpired deletion receipts" (`receipt_operation` does the lookup, `deletion_service.py:40-47`; `deletion_status` only projects status/phase/error_code, `:50-54`).

Checked and correct (examples): 13 of 14 entry-table rows (the Tasks row slice10 lost to the cut tail is back, `:52`); web entry points (`AccountDeletionSection`, `useAccountDeletionController`, `AcceptPlanButton` → `ConfirmAcceptDialog` whose `onConfirm` → `accept.mutate` is the only submit path `proposal-review.tsx:160-222`, `:419-432`; `onConfirm={(intent) => vm.remove.mutate(intent)}` `goal-detail.tsx:572`); background consumers (`recover_account_deletions`, `limit(4)`, advisory lock docstring, `erase_account_data` by phase); 5 flow-diagram edges; session touch, `logout`; `_google_login_branch`; `_google_link_branch` steps (`routes.py:945-991`); `provision_invited_account_in_uow` (`public.py:386-397`); reauthentication, `change_password`, `google_unlink`; `accept_account_deletion` writes; `process_account_deletion`/`recover_account_deletions` writes; **`recover_bootstrap_account_in_uow` "reads the `Owner` and flushes"** (slice10 V "reads the owner's session state" is fixed); goal lifecycle; `accept_plan` milestones; error-layer paragraph; `_account_session` 401 cases and `get_active_account` rules; 5-row guard table (`_csrf_signature` 503, `_require_recent_reauthentication` 403 `routes.py:425-430`, `55P03` → 409, `_lock_auth_session` 401, `authorize_account_erasure` `PermissionError` with statuses queued/running/failed `deletion_service.py:15-39`); revision guards and `GoalConflict` → rollback → `TaskConflict` (`tasks/public.py:653-655`); entity `ValueError` text (`:364-365`), idempotency and `task_id_conflict`, IANA timezone; task `_call` mapping; `AcceptError`; `_calculate_progress`; `_lock_goal`; tasks facade summary; approval-gated tool writes (`tasks/tools.py:1`, `:55-59`); `authorize_account_erasure`; finalize order, account-1 tombstone values, completion fields and `expires_at` = `completed_at` + 7 days (`deletion_worker.py:18-57`).

Fixed vs slice10: key_flows `:140` W (`export_page` "runs" `validate_export_fences`) is gone (no such sentence on any page). The slice10 V "`create_task_in_uow`, which first checks … with `session.scalar`", "Task writes raise specific guards before persisting." (dangling intro) and "Unexpired deletion receipts are looked up to resume erasure" are gone; the entry table is complete; the duplicate removals of slice10 are not needed. Still there: the goal-progress W (fifth wording), the `csrf_hash` and `refreshCurrentGoal` V.

Broken text: the Purpose section holds only a meta paragraph (`:29`) after three blank lines (`:26-28`), and its Sources line `public.py:296-302` (`_calculate_progress`) does not match it. `:123` (accept-plan flow) has no Sources line (cut tail 2); one more Sources line was cut to "Sources: [mod" (cut tail 1; `:127`, the Error Handling intro, is the paragraph without one).

### configuration.md (n 34: C 24 / W 0 / V 10)

Removals: 11 meta (#76-#86; all right as meta; #85 is "Sources: [context:none]"), 1 sources (#87, a bare "Sources:" label), 1 tidy (#88, the list item `- [core/auth/service.py:1-32]()` under it). Issue `no_citation_section:Build and Deployment`.

W: none.

V: `:25` "Those sections only record that gap." (dangling: meta #76-#78 removed the paragraph that named "those sections" and "that gap"; a clause-level meta removal left the tail of the third sentence as a sentence of its own); `:33` "Values are grouped by the area they govern." (table intro); `:54`-`:56` "Its default is not shown." ×3 (meta, about the material); `:63` "The unlabeled settings above are read in these locations:" (an intro whose only content is a Sources line); `:69` "Not covered by the indexed sources. The cited file below is the only indexed source provided, …" (meta, and dangling: "the cited file below" was the `service.py` list item, removed as #88; written by the repair pass for the empty section); `:73` "The only environment-dependent settings visible in the context are `public_origin` and `secure_cookies` …" (meta; also too narrow: `session_idle_hours` and `multi_workspace_enabled` come from the same settings object, `dependencies.py:123-137`) and "Environment profiles should be documented once their source is available." (meta).

Checked and correct: purpose sentence pair; all 16 value rows (`dependencies.py:18`, `:20`; `routes.py:67`, `:176-178`; `deletion_routes.py:31`, `:33`; `goals/public.py:114-115`; both `ERASURE_TABLES`; `erasure_order` 60; goals `enabled: bool = True` `descriptor.py:16`; tasks `id`/`version`); the four setting facts (`multi_workspace_enabled` read from `request.app.state.settings` in `goals/routes.py:81` and tools; `public_origin` vs `Origin` `_origin_allowed` `dependencies.py:49-51`; `secure_cookies` on the receipt cookie `deletion_routes.py:42-50`; `session_idle_hours` via `getattr`, applied only for an `int` `dependencies.py:124-125`); `ERASURE_TABLES` in two modules.

Fixed vs slice10: the false removal #81 (`_LOGIN_*`) does not recur; the three `_LOGIN_*` values are now table rows. The dangling "They set …" is gone. "default not in the provided material" in a table cell is gone. The slice10 Build-and-Deployment "Sources:" + unlinked list item (`:58-59`) is gone: this run's repair wrote the same shape (`Sources:` + `- [core/auth/service.py:1-32]()`), and #87/#88 removed both lines (Y11 4b in action); the cost is the dangling "The cited file below" at `:69`. New meta survivors: "Its default is not shown." (×3), "visible in the context", "indexed sources".

Broken text: `:25` dangling; `:69` dangling "cited file below"; Build and Deployment has no Sources line (expected; the section has no claim).

### Index pages (n 10: C 6 / W 1 / V 3)

`index--architecture`, `index--flows`, `index--operations`, `index--overview` (1 entry each), `index--components` (6 entries). W: `index--architecture` "… with matching web UI modules under apps/web/modules." (wrong path; same item as modules-tasks `:21`). V: `index--components` web goals "reviewing and accepting AI-proposed goal plans", `index--flows` "AI-proposed plan acceptance" (AI unverified); `index--operations` "… across modules and the web app" (the configuration page lists no web-app value). The other six match their pages and the source. Link labels "Web Account UI (apps/web/modules/account)" etc. carry the same wrong path (labels only, not scored). The slice10 "Components"-labelled first link is fixed ("Core Authentication (core/auth)").

## Totals

| Run | n | C | W | V |
|---|---|---|---|---|
| slice11 | 932 | 842 (90.3 %) | 16 (1.7 %), 10 items | 74 (7.9 %) |
| slice10 | 958 | 868 (90.6 %) | 8 (0.8 %), 7 items | 82 (8.6 %) |
| slice9 | 984 | 897 (91.2 %) | 17 (1.7 %), 14 items | 70 (7.1 %) |
| slice8 | 986 | 90.2 % | 16 (1.6 %) | 8.2 % |
| slice7 | 938 | 91.8 % | 21 (2.2 %) | 6.0 % |

Per page (n/C/W/V): overview 49/41/1/7; architecture 156/146/2/8; core-auth 120/116/1/3; modules-tasks 130/124/2/4; modules-goals 115/101/4/10; web account 60/55/3/2; web goals 76/68/1/7; web tasks 58/52/0/6; key_flows 124/109/1/14; configuration 34/24/0/10; index 10/6/1/3.

W items (10 items, 16 sites): (1) wrong web path `apps/web/modules/…` (modules-tasks `:21`, account `:27`, web goals `:23`, `index--architecture`; 4 sites); (2) auth persistence "private" (architecture `:157`, `:173`; 2 sites, carry-over); (3) `GoalService` facade routing (modules-goals `:92` + diagram edge; slice9 W back); (4) `public.py` "holds the routes" (modules-goals `:24`, `:49`); (5) `_google_link_branch` "owner cannot be locked" (core-auth `:183`, carry-over); (6) `_task_goal_locator` "no matching goal" (modules-tasks `:162`, slice9 W back); (7) `AccountDeletionIntro` "to load the deletion preview" (account `:74`); (8) `!latest` guard "does not raise an error … simply stops" (account `:113`, carry-over); (9) goal progress "calculated … rather than entered by hand" (key_flows `:165`, carry-over); (10) "three top-level areas" (overview `:31`).

Reading: W doubles against slice10 (8 → 16 sites, 0.8 % → 1.7 %), back to the slice9 level. The rise is not from the checks: 4 sites are one engine-caused item (item 1, see Task 5), 4 are the slice10 carry-overs that the Y11 rules 6a/6b were built for and did not catch in their new wording, 2 are slice9 W that slice10 had right and this regeneration got wrong again (items 3, 6), and the rest are new writer statements. V falls 0.7 points: raw/garbled labels (architecture, overview), "supplied context" and "layering is described in the component text" meta are gone; new meta survivors are "available context", "visible in the context", "Its default is not shown", "The source material does not name". "AI-proposed" sites: 13 (slice10 about 15). C is flat (90.3 % against 90.6 %). n is 26 lower: overview lost its diagrams and endpoint paragraphs, web tasks and configuration are shorter; goals and key_flows are longer.

## Task 2: slice10 W items

| slice10 item | Status | Where in slice11 |
|---|---|---|
| architecture :173 "Session persistence stays private to the auth module" | still wrong | architecture `:173` ("Session persistence is private to the auth module") and a broader sister sentence `:157` ("private models are not exposed outside their owners"); importers outside the snapshot, D-41 keep |
| core-auth :34/:93 handlers "delegate to the auth services" | fixed (regeneration) | not in the text |
| core-auth :189 `_google_link_branch` returns `None` when the owner lock fails | still wrong | core-auth `:183` |
| core-auth :201 "Session guards raise in three cases" | fixed (regeneration) | replaced by a per-function guard table (C) |
| key_flows :130 "Goal progress is derived, not entered by hand" | still wrong | key_flows `:165` ("calculated from milestones rather than entered by hand"); Y11 6b `stored` did not fire ("rather than", no "not") |
| key_flows :140 `export_page` "runs" `validate_export_fences` | fixed (regeneration) | no such sentence on any page |
| account :119 `!latest` guard "nothing is surfaced" | still wrong | account `:113` ("does not raise an error, so the reload action simply stops"); Y11 6a `guard` did not fire |

Counts (7 items): fixed 3 (all by regeneration), still wrong 4, removed rightly 0, vague 0. No `guard` or `stored` unit fired in this run, so neither Y11 W rule has yet removed a W on live text; the replay fires (guard 1, stored 1) were on slice10's wording.

Slice9 W that slice10 had fixed and that are back in a new form: modules-goals `GoalService` routing (item 3) and modules-tasks `_task_goal_locator` condition (item 6). Slice10 V that are W now: `AccountDeletionIntro` export link (now given a wrong purpose, item 7).

## Task 3: removed units (88)

| # | Page | Check | Verdict | Note |
|---|---|---|---|---|
| 1-4 | overview | label | right (V) | raw `[C1]…[C6]`, `[E1]` in prose and Sources lines |
| 5, 7 | overview | meta | right (V) | "provided context does not include build or run commands" |
| 6 | overview | meta | right (V) | "The context shows their contents but not a complete folder list." Side effect: without it, `:31` "three top-level areas" reads as a repo fact (W) |
| 8 | overview | meta | right (V) | "The context does not name the web framework." |
| 9 | overview | meta | right as cleanup | the Technology Stack Sources line ending in "," (had held `[E1]`); its three cites stay inline in `:72`, `:74` |
| 10 | overview | duplicate | right (V) | twin kept at `:57` |
| 11 | overview | identifier | right (W) | "The web UI lives under `apps/web/modules`." (no such path) |
| 12-14 | overview | sources-merge | right, **#12 misplaced** | cites kept; #12 moved `deletion_routes.py:84-133` up to `:82`, leaving `:88` "in the range below" with no line |
| 15-19 | architecture | meta | right (V) | context/page talk; #17 + #18 left `:36` "Refer to it for the overall layout." |
| 20 | architecture | duplicate | right (C, twin kept) | goals client calls, kept at `:69` |
| 21 | architecture | duplicate | right (W, twin kept) | "private models are not exposed outside their owners"; the kept twin `:157` is W |
| 22 | architecture | label | right (V) | `table:http_endpoints` span of #33 |
| 23 | architecture | identifier | right (W) | `apps/web/modules` |
| 24-29 | architecture | sources-merge | right, **#29 misplaced** | cites kept; #29 moved `tasks/public.py:569-665` from after `:211` up into `:197` |
| 30-32 | architecture | sources | right as prose, **cites dropped** | repair-written cite-only lines in `[path](path)` form for Purpose (8 cites: `goals/descriptor.py:1-42`, `tasks/descriptor.py:1-41`, `goals/routes.py:62-63`, `goals/tools.py:67-67`, two `api.ts`, two `models.py`); Purpose ends with no Sources; `goals/tools.py` is then cited nowhere on the page |
| 33 | architecture | meta | right (V) | "listed in the table on this page" |
| 34 | core-auth | identifier | right (W) | `apps/web/modules` |
| 35 | core-auth | dangling | **wrong** (C) | "This component exposes its own HTTP interface under `/api/v1/auth`." is true and self-contained ("This component" is the page subject, not an antecedent of #34). New shape: the Y11 `_dangling_after` chain fired on a page-subject opener. Nothing lost (`:80` says the same). |
| 36 | modules-goals | identifier | right (W) | `apps/web/modules` |
| 37-48 | modules-goals | sources-merge | right | cites kept; one line moved down to a better-fitting paragraph (`:125`) |
| 49 | modules-tasks | verb | right (W) | `create_task_in_uow` does not reconcile goal milestones (`tasks/public.py:390-445`); `create_task` does (`:468`) |
| 50-57 | modules-tasks | sources-merge | right | cites kept |
| 58 | web account | count | right (W) | "four REST endpoints" (the module calls ten) |
| 59-60 | web account | sources-merge | right | identical `google-link.tsx:53-97` lines |
| 61 | web goals | meta | right (V) | "The context lists no events …" |
| 62 | web goals | meta | **wrong** (C) | "Its only outbound interface is the HTTP contract above, so the web UI reaches goal data only through these six calls." is true (only `api.ts` calls `apiRequest`; other imports are types and helpers). Removed with #61 by the pronoun chain ("Its" = the page subject). Nothing lost: `:54` keeps "calls six REST endpoints". |
| 63 | web goals | meta | right | the removed paragraph's Sources line; `api.ts:13-79` merged into `:65` |
| 64-69 | web goals | sources-merge | right | cites kept |
| 70 | web tasks | meta | right (V) | "in the provided material" |
| 71 | web tasks | duplicate | right (C, twin kept) | twin `:41` |
| 72 | web tasks | identifier | **wrong** (C) | table row `TaskFields` / `dueAt` / pattern `/(Z\|[+-]\d{2}:\d{2})$/i`: `TaskFields` shows an inline alert when a due instant lacks the offset (`task-form.tsx:107-110`). Same shape as slice9 false removal #30 (regex in a table cell read as an identifier). **Content lost**: the `TaskFields` inline check (the pattern itself survives on the `handleSubmit` row and at `:82`). |
| 73-75 | key_flows | meta | right | page-organization sentences; #75 their Sources line (cite kept twice) |
| 76-86 | configuration | meta | right (V) | "supplied context" family; #78 left `:25` "Those sections only record that gap."; #85 "Sources: [context:none]" |
| 87 | configuration | sources | right | bare "Sources:" written by the repair pass |
| 88 | configuration | tidy | right as prose, **cite dropped** | `- [core/auth/service.py:1-32]()` under #87; `service.py` stays in the page's file list with no cite in the body; left `:69` "The cited file below" dangling |

False removals: **3 of 88** (#35, #62, #72), or 3 of the 51 non-merge removals (slice10: 7 of 81, 7 of 47). True content lost: one fact, the `TaskFields` inline offset check (#72); #35 and #62 say again what another sentence on the same page says. Citations dropped without prose: 8 repair cites on architecture Purpose (#30-#32) and 1 on configuration (#88); none of the pre-check cites (script: every `path:range` of `pre_check_pages` is on its final page, all 15 pages).

Recurrence of the 7 slice10 false-removal shapes:
| slice10 # | Shape | Recurs? |
|---|---|---|
| 4, 5 | identifier on `Component.prop` names | no (no dotted prop span in this text; no identifier removal of that form) |
| 6 | call_pair on handlers with HTTP routes | no (call_pair fired 0 times; the deletion-flow sentence on overview `:68` is kept) |
| 17 | call_pair on "handle X through `f`" | no (overview `:59` and architecture `:103` name handlers with routes, kept) |
| 38 | identifier on a module outside the included dirs | no (the delegation is written without the dotted name; kept, modules-tasks `:119`) |
| 60 | call_pair on a list of wrapped functions | no (`fetchTasksByIds` kept, web tasks `:33`) |
| 81 | identifier on a glob (`_LOGIN_*`) | no glob in this text; the three values are table rows |

New shapes: dangling chain on a page-subject opener (#35 "This component …", #62 "Its …"); the slice9 #30 shape is back (#72, identifier on a regex table cell).

Truncated tails (5):
1. overview "Sources: [deletion_routes.py:58-59] [:84-85] [:136-137] [deletion_worker.py:167-167] [apps/web/src/modules/account/account-": the deletion-flow paragraph's Sources line; `:68` has none. The deletion routes are cited on `:23`, `:82`, `:86`; no prose lost.
2. overview "| `_LOGIN_FREE_FA": a config-table row. Lost from this page only (the three `_LOGIN_*` values are on architecture `:213` and configuration).
3. modules-goals "Sources: [modules/goals/public.py": the export-guard paragraph's line; `:172` has none.
4. key_flows "Sources: [mod": a cite fragment; the Error Handling intro `:127` has no line.
5. key_flows "Sources: [proposal-review.tsx:160-222] [goals/routes.py:166-167] [goals/public.py:1036] [:942] [core/auth/": the accept-plan paragraph `:123`'s line; those cites are on modules-goals and web goals.

## Task 4: Y11 live checks

- **4a whole-file losses.** None for the generator text: every `path:range` of `pre_check_pages` is on its final page (script, 15 pages; slice10 had 8 whole-file cites dropped on overview and web account). The loss moved to the repair pass: the architecture Purpose repair wrote three cite-only lines in `[path](path)` form (not `[path]()`), which the 4a rule does not label, so `sources` removed them (#30-#32): 8 cites, and `goals/tools.py` ends up cited nowhere on architecture. Configuration: the repair's `service.py:1-32` list cite was removed (#88); `service.py` is in the page's file list with no body cite.
- **4c raw labels and glued names.** 0 raw `[C1]`/`[E2]`/`[C3]()` labels on any page (script over all 15 final pages); `label` removed 5 entries. 0 glued capability names (no run of 16+ lowercase letters outside code spans except "reauthentication"; overview `:21` reads cleanly). The trigger fix holds on live text.
- **4e merged Sources line after a later paragraph.** Two downward moves, both harmless: modules-goals `public.py:161-279` (diagram → export paragraph `:125`, where it fits better) and web tasks `task-list.tsx:1-434` (purpose intro → after the bullet list `:37`). New: two **upward** moves, both harmful: overview #12 (`deletion_routes.py:84-133` from after `:88` up into `:82`; `:88` ends "…are in the range below." with nothing below) and architecture #29 (`tasks/public.py:569-665` from after `:211` up into the route-roles line `:197`; `:211` has no Sources line). The merge keeps the first line that already holds the cite and drops the later one, whichever paragraph owns it.
- **4b bare "Sources:" + unlinked list item.** None left (script: 0 bare labels, 0 unlinked list items). The configuration repair produced exactly that shape again; #87 and #88 removed both lines.
- **Dangling openers after removals.** Left: architecture `:36` "Refer to it …" (after meta #17/#18), configuration `:25` "Those sections only record that gap." (after meta #78, clause-level), configuration `:69` "The cited file below …" (after tidy #88), overview `:88` "… in the range below." (after merge #12), web tasks `:86` points at a removed table row (#72). The Y11 `_dangling_after` chain fired once, wrongly (#35); the pronoun chain in the meta path took one true sentence (#62). "the same file" occurs once (modules-goals `:52`) with a valid antecedent (`:49`, `public.py`). No "also"-led orphan. Slice10 had 5 dangling sites, 3 after false removals; slice11 has 5, none after a false removal, 4 after right removals or merges.
- **Citation names (68/83, 15 problems).** All 15 cited ranges are narrow ranges inside the function the sentence names, so the cites support the sentences; **0 real defects**:

| Page | Cite | Names in sentence | What the lines are |
|---|---|---|---|
| core-auth | `routes.py:414` | `_login_verify`, `AuthSession`, `Owner` | `session.add(auth_session)` inside `_login_verify` (`:335-417`) |
| core-auth | `deletion_worker.py:123-152` | `process_account_deletion` | phase/cursor update and commit inside it (`:60-163`) |
| core-auth | `deletion_cleanup.py:115-151` | `process_account_deletion` | `_erase_database_stage`, "one session and commit per table": the row's second clause |
| core-auth | `deletion_worker.py:182-195` | `recover_account_deletions`, … | the pending-operation query inside it (`:166-202`) |
| modules-goals | `public.py:690-691` | `update_goal`, … | the 100-reference guard inside `update_goal` |
| modules-goals | `public.py:737-738` | `get_goal`, … | `if goal is None: raise GoalMissing` inside `get_goal` |
| modules-goals | `public.py:400-401` | `_lock_goal`, … | `raise GoalMissing` inside `_lock_goal` |
| modules-goals | `public.py:432-433` | `lock_owned_goal_links`, … | "at most two distinct goals" guard inside it |
| modules-goals | `public.py:449-450` | `lock_owned_goal_links`, … | "Goal link is missing or foreign" guard |
| modules-goals | `public.py:497-498` | `reconcile_task_milestone`, … | "bounded to two goals" guard inside it |
| modules-goals | `public.py:529-534` | `reconcile_task_milestone`, … | `revision_exhausted` guard inside it |
| modules-goals | `public.py:905-906`, `:919-925`, `:930-938` | `_check_plan_bounds` | its 1000-manifest, 100-reference and milestone-ID guards |
| web tasks | `task-form.tsx:284-289` | `TaskForm` | `handleSubmit` inside `TaskForm` (`:230`) |

  The drop from 30/30 to 68/83 is a denominator effect: the writer now cites each guard line separately in error-handling tables and paragraphs, and those guard lines (`if …: raise …`) do not repeat the function name the checker looks for. No Y11 change could cause it: Y11 touched `page_checks.py`/`validate.py` removal rules and raw-label deletion only, not citation ranges or label-to-path mapping, and the 15 cites are all in the pre-check text (no repair or merge edited them). A checker fix (accept a cite inside the named function's span) would put the rate at 83/83.
- **Run facts** (confirmed): 169 s (`slice11-design_timeline.log`), 15/15 pages, largest prompt 7,942 tokens (`write.section`), 97 calls (220,771 in / 46,473 out), 799 citations (checker; `citations_final` 653/653 grounded), file and range 100 %, `removed_units` 88 with the counts above, `truncated_tails` 5, issues as listed in the header.

## Task 5: remaining W by cause

| Cause | Sites | Kind | Code rule without false removals? |
|---|---|---|---|
| Engine component label drops `src`: `component_of` (`api/services/wiki/understanding/files.py:70-84`) names the web components `apps/web/modules/<x>`, and that label reaches the writer, the component diagram, the index link labels and the prose | 4 (modules-tasks `:21`, account `:27`, web goals `:23`, `index--architecture`) | engine, not model | Yes, at the source: label a component with its real directory (keep `src` in the display path, or pass the real directory to the writer). A backup check (drop a backticked path that exists nowhere in the repo tree) is sound; the identifier check already does it for the bare 3-segment form (#11, #23, #34, #36). |
| Exclusivity of auth persistence | 2 (architecture `:157`, `:173`) | model wording, check blind (D-41) | Only on whole-repo runs: the importers are outside the snapshot. No sound rule for a partial run. |
| `GoalService` described as the path writes take | 2 (modules-goals `:92`, diagram edge) | model wording | Narrow: for "go/change through the `X` facade/class", drop when `X` has no caller in the snapshot and the snapshot's routes call the module functions directly. Safe only with both conditions; whole-repo safest. |
| A file said to contain routes it does not define | 2 (modules-goals `:24`, `:49`) | model wording | Yes: "contains/holds … routes" about a snapshot file with no route decorator → drop the clause. Narrow but sound. |
| Negated manual value with "rather than" | 1 (key_flows `:165`) | check gap (Y11 6b) | Yes: add "rather than / instead of" to the `_NOT_STORED` negation (same `Goal.manual_progress` column test). |
| Silent-guard claim with "does not raise an error / simply stops / plain return" | 1 (account `:113`) | check gap (Y11 6a) | Yes: widen `_SILENT_CLAIM`; the guard-block-call test (`setReloadError(true)` before `return`) already keeps it sound. |
| Prose condition of a `None` return (`_google_link_branch`) | 1 (core-auth `:183`) | model wording | No sound rule (as slice10). |
| Prose condition of a raise (`_task_goal_locator`) | 1 (modules-tasks `:162`) | model wording | No sound rule (task-vs-goal noun swap in a condition). |
| Purpose clause on a UI call (`AccountDeletionIntro` "to load the preview") | 1 (account `:74`) | model wording | No sound rule. |
| Folder count with the hedge removed | 1 (overview `:31`) | model wording plus a meta removal | Yes but tiny: "N top-level (areas/folders)" vs the repo root; or keep the meta check from taking a hedge that qualifies the previous sentence. |

Sound rules would cover 11 of 16 sites (6 with the engine label fix alone plus the two Y11 widenings); 3 sites have no sound rule, 2 are whole-repo only.

## Task 6: verdict

**Not closable on the stated bar, but close.** W is 1.7 % (16 sites, 10 items), above the 1 % bar and double slice10's 0.8 %. False removals are better than slice10 (3 of 88 against 7 of 81; 1 small fact lost against 2), and every slice10 broken-text class is gone on live text: raw labels 0, glued names 0, bare "Sources:" 0, unlinked list items 0, "the generated," cuts 0, whole-file losses of generator cites 0. Two broken shapes remain or are new: dangling sentences after meta clause removals and merges (5 sites), and a merge that moves a Sources line **up** into an earlier paragraph (2 sites). The citation-name drop is a checker heuristic, not a defect (0 of 15 real).

The W rise is mostly not the writer's fault in the usual sense: 4 of 16 sites come from the engine's component label, and 2 more are the carry-overs the Y11 rules were written for, missed by one word each. With the three must-fix items below, this run would score about 10 W sites (1.1 %); the remainder is prose paraphrase that varies run to run (slice9 1.7 %, slice10 0.8 %).

Must-fix (short list):
1. **Component display path keeps `src`** (`files.py` `component_of`, or the label passed to the writer/diagram/plan): removes the single largest W item (4 sites) and the wrong paths in the component diagram and index link labels.
2. **Widen the two Y11 W rules by their missed phrasing**: `_NOT_STORED` "rather than / instead of … entered by hand", `_SILENT_CLAIM` "does not raise an error / simply stops / plain return". Both long-running carry-overs (goal progress, `!latest` guard) survive only on these words.
3. **Sources merge must not move a line upward** (keep the later paragraph's line when an earlier line already has the cite, or drop only the duplicate cite, not the line): fixes overview `:88` and architecture `:211`.

Optional, cheap: exempt page-subject openers ("This component", "This module", "Its" at page scope) from the dangling and pronoun chains (#35, #62); skip identifier checks inside regex code spans in table cells (#72, second time).
