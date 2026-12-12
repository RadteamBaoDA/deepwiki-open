# Web Goals Feature Module (apps/web/modules/goals)

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/goals/goal-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx)
- [apps/web/src/modules/goals/goal-current-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx)
- [apps/web/src/modules/goals/goal-progress-bar.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts)
- [apps/web/src/modules/goals/goal-list.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx)
- [apps/web/src/modules/goals/types.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts)
- [apps/web/src/modules/goals/goal-skin.css](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css)
- [apps/web/src/modules/goals/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts)
- [apps/web/src/modules/goals/public-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts)
</details>

## Purpose and Scope

The goals feature module is the web UI for viewing, creating, editing, and deleting strategic goals, and for reviewing and accepting AI-proposed goal plans. It lives in `apps/web/src/modules/goals`, and its public barrel `index.ts` re-exports `GoalDetail`, `GoalForm`, `GoalList`, and `ProposalReview` so other modules import from a single place.

Sources: [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

`public-api.ts` re-exports the non-component types `Goal`, `GoalStatus`, `Milestone`, and `PlanProposal`, so data and helper code can use them without loading the React component graph.

Sources: [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3)

## Responsibilities

- List goals with keyword and status filters, using an infinite query or an explicit list of IDs (`GoalList`).
- Show goal details, with an inline edit form or a read view, and a delete confirmation dialog (`GoalDetail`, `DeleteGoalDialog`).
- Create and edit goals, including a draft milestone editor (`GoalForm`, `MilestoneEditor`).
- Review an AI-proposed plan and accept it through a confirmation dialog (`ProposalReview`, `ConfirmAcceptDialog`).
- Track the goal revision used for each write, and ask the owner to reload when the server revision has moved.
- Render progress as a 10-cell ASCII bar for the terminal skin (`asciiProgressBar`).

Sources: [apps/web/src/modules/goals/goal-list.tsx:146-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L146-L210) [apps/web/src/modules/goals/goal-detail.tsx:90-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L90-L152) [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93) [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436) [apps/web/src/modules/goals/goal-progress-bar.ts:10-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L10-L14)

## Key Files and Symbols

| File | Role | Key symbols |
|---|---|---|
| `api.ts` | Client wrappers for `/api/v1/goals` through `apiRequest`, with CSRF headers on writes | `fetchGoals`, `fetchGoalsByIds`, `createGoal`, `updateGoal`, `deleteGoal`, `acceptPlan`, `getGoal` |
| `goal-detail.tsx` | Detail view, controller hook, and write mutations | `GoalDetail`, `useGoalDetailController`, `useGoalWriteMutations`, `DeleteGoalDialog`, `GoalReadView` |
| `goal-form.tsx` | Create and edit form with milestone editor and save mutation | `GoalForm`, `GoalFields`, `MilestoneEditor`, `GoalSaveError`, `GoalFormActions`, `draftMilestone` |
| `proposal-review.tsx` | Review and acceptance of AI-proposed plans | `ProposalReview`, `usePlanAcceptance`, `ConfirmAcceptDialog`, `AcceptPlanButton`, `AcceptanceReceipt`, `AcceptError` |
| `goal-list.tsx` | List, cards, notices, and pager | `GoalList`, `GoalCard`, `GoalPager` |
| `goal-current-review.tsx` | Read-only view of the current server goal, with a button to adopt its revision | `CurrentGoalReview` |
| `types.ts` | Type declarations only | `Goal`, `Milestone`, `PlanProposal`, paginated page shapes |
| `goal-progress-bar.ts` | ASCII progress rendering | `asciiProgressBar` |
| `goal-skin.css` | Terminal skin rules for progress bars | Presentation only |

Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87) [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577) [apps/web/src/modules/goals/goal-form.tsx:1-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L1-L435) [apps/web/src/modules/goals/proposal-review.tsx:1-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L1-L436) [apps/web/src/modules/goals/goal-list.tsx:1-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L1-L243) [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31) [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116) [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Interfaces and Dependencies

The module consumes these HTTP endpoints. Each is a thin wrapper around `apiRequest`, and mutating calls send CSRF headers.

| Client function | Method and path | Source |
|---|---|---|
| `fetchGoals` | GET `/api/v1/goals` | [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14) |
| `getGoal` | GET `/api/v1/goals/{id}` | [apps/web/src/modules/goals/api.ts:17-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L17-L19) |
| `createGoal` | POST `/api/v1/goals` | [apps/web/src/modules/goals/api.ts:43-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L43-L52) |
| `updateGoal` | PATCH `/api/v1/goals/{id}` | [apps/web/src/modules/goals/api.ts:55-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L55-L64) |
| `deleteGoal` | DELETE `/api/v1/goals/{id}` with `expected_revision` query | [apps/web/src/modules/goals/api.ts:67-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L67-L75) |
| `acceptPlan` | POST `/api/v1/goals/{id}/accept-plan` | [apps/web/src/modules/goals/api.ts:78-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L78-L87) |

Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87)

`fetchGoalsByIds` loads up to 100 unique IDs, four at a time. A 404 marks an entry as missing, and other errors are rethrown.

Sources: [apps/web/src/modules/goals/api.ts:22-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L22-L40)

The module uses React Query for reads and mutations, and `useTranslations('taskGoal')` for copy. It also uses `uuid7` for draft milestone IDs. The module emits no events in the provided text. After writes it invalidates the `goals`, `tasks`, and `task` query keys.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L332) [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316) [apps/web/src/modules/goals/goal-form.tsx:327-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L327-L329)

The following sequence shows the plan acceptance path.

```mermaid
sequenceDiagram
  participant Owner
  participant PR as ProposalReview
  participant UPA as usePlanAcceptance
  participant API as acceptPlan
  participant Srv as Goals API
  Owner->>PR: Click accept plan
  PR->>Owner: Open ConfirmAcceptDialog
  Owner->>PR: Confirm
  PR->>UPA: mutate reviewed proposal
  UPA->>API: acceptPlan(goalId, proposal, csrf)
  API->>Srv: POST accept-plan
  Srv-->>API: PlanAcceptanceResult
  API-->>UPA: result
  UPA->>UPA: set receipt, invalidate goals and tasks
```

Sources: [apps/web/src/modules/goals/proposal-review.tsx:249-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L249-L279) [apps/web/src/modules/goals/proposal-review.tsx:160-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L160-L222) [apps/web/src/modules/goals/api.ts:78-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L78-L87)

## Data and State

Goal data is read through React Query under the key `['goal', id]`. The initial data is the goal passed in as a prop. `ownerVerified` becomes true only after a fetch succeeds and no fetch is in flight.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L332) [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436)

The detail controller tracks `expectedRevision`, the revision sent with each write. It starts from `goal.revision` and resynchronizes to the current revision only when no conflict, milestone conflict, or delete confirmation is active. After a save, the form sets the revision to the saved value. A successful milestone update also sets it.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L366) [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316) [apps/web/src/modules/goals/goal-detail.tsx:545-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L545-L549)

When the user reviews a fresh server copy after a conflict, `acceptCurrentGoalRevision` writes that snapshot into the cache, adopts its revision, and clears stale mutation errors.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:368-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L368-L375)

Goal deletion removes the `['goal', id]` cache entry and invalidates list and task queries. Plan acceptance stores the receipt in local state and sets the cache to `result.goal`.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:273-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L296) [apps/web/src/modules/goals/proposal-review.tsx:249-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L249-L279)

Milestone drafts are held in local form state. New milestones get a `uuid7` ID, `task_id: null`, and their order from list position. The form caps milestones at 100.

Sources: [apps/web/src/modules/goals/goal-form.tsx:327-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L327-L329) [apps/web/src/modules/goals/goal-form.tsx:390-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L390-L395)

## Error Handling

Input checks in the form:
- Title is required and limited to 500 characters. Submit is disabled while the title is blank or a save is pending.
- Milestone titles and the new-milestone input are limited to 500 characters.
- The milestone list is limited to 100 entries, and the add button is disabled at that limit.
- Progress is a number from 0 to 100, shown only when manual progress is enabled.

Sources: [apps/web/src/modules/goals/goal-form.tsx:157-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L157-L231) [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93) [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435)

Proposal checks:
- A proposed task may not set both `due_at` and `due_date`. A `due_at` must end in `Z` or a `±HH:MM` offset.
- If any deadline is invalid, the module shows `InvalidDeadlinesAlert`, and `AcceptPlanButton` stays disabled.
- Acceptance is blocked when the proposal's `expected_revision` differs from the current goal revision. The button then reads as stale.
- The confirm action runs only when the confirmation matches the goal ID, the owner is verified, and the revision still matches.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L304-L309) [apps/web/src/modules/goals/proposal-review.tsx:312-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L312-L319) [apps/web/src/modules/goals/proposal-review.tsx:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L147-L154) [apps/web/src/modules/goals/proposal-review.tsx:160-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L160-L222)

Conflicts (HTTP 409) are detected from `ApiError` in the save, milestone, delete, and acceptance flows. The UI then offers a reload of the current goal, and the user must review it before retrying. Other errors map to translated messages through `ownerFailureKey`, with a retry button for read failures.

Sources: [apps/web/src/modules/goals/goal-form.tsx:96-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L96-L114) [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387) [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144) [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301) [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316)

The delete dialog cannot close while a write is pending. A failed delete closes the dialog and clears the delete intent. The delete control is hidden from admin viewers.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:567-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L567-L572) [apps/web/src/modules/goals/goal-detail.tsx:273-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L296)