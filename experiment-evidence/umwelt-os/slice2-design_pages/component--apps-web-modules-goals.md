# Web Goals UI Module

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

This component is the web goal management UI and client API layer in `apps/web/src/modules/goals`. It lets owners view, create, edit, and delete strategic goals, and review and accept AI-proposed goal plans. It sits in the web app and calls the backend `/api/v1/goals` endpoints through its own API wrappers.

Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87); [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6)

## Responsibilities

- Fetch goal pages and individual goals, with optional status, keyword, and cursor filters (`fetchGoals`, `getGoal`).
- Create, update, and delete goals through CSRF-protected calls that carry a revision (`createGoal`, `updateGoal`, `deleteGoal`).
- Edit goal fields and draft milestones in a form, and handle save conflicts (`GoalForm`, `MilestoneEditor`, `GoalFields`).
- Show goal details, milestone checklists, and delete confirmation (`GoalDetail`, `MilestoneList`, `DeleteGoalDialog`).
- Review an AI-proposed plan and accept it through a confirmation dialog (`ProposalReview`, `ConfirmAcceptDialog`, `acceptPlan`).
- Render a read-only view of the current server goal so the owner can adopt its revision (`CurrentGoalReview`).

Sources: [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14) ; [apps/web/src/modules/goals/api.ts:43-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L43-L75) ; [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93) ; [apps/web/src/modules/goals/goal-detail.tsx:90-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L90-L152) ; [apps/web/src/modules/goals/proposal-review.tsx:160-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L160-L222) ; [apps/web/src/modules/goals/goal-current-review.tsx:8-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L8-L31)

## Key Files and Symbols

| File | Main symbols | Role |
|---|---|---|
| `api.ts` | `fetchGoals`, `fetchGoalsByIds`, `getGoal`, `createGoal`, `updateGoal`, `deleteGoal`, `acceptPlan` | HTTP wrappers over `apiRequest` |
| `goal-detail.tsx` | `GoalDetail`, `useGoalDetailController`, `useGoalWriteMutations` | Goal detail view, queries, local state, and delete/milestone writes |
| `goal-form.tsx` | `GoalForm`, `GoalFields`, `MilestoneEditor`, `GoalFormActions`, `GoalSaveError`, `draftMilestone` | Create and edit form |
| `proposal-review.tsx` | `ProposalReview`, `usePlanAcceptance`, `AcceptPlanButton`, `AcceptError`, `AcceptanceReceipt` | AI plan review and acceptance |
| `goal-list.tsx` | `GoalList`, `GoalCard`, `GoalPager` | Paginated goal list |
| `goal-current-review.tsx` | `CurrentGoalReview` | Read-only current goal view |
| `goal-progress-bar.ts` | `asciiProgressBar` | Terminal progress bar |
| `types.ts`, `public-api.ts` | Goal, Milestone, PlanProposal, GoalStatus types | Type declarations only |
| `index.ts` | Barrel exports | Single import point for other modules |
| `goal-skin.css` | Progress bar rules | Presentation only |

Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87); [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577); [apps/web/src/modules/goals/goal-form.tsx:1-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L1-L435); [apps/web/src/modules/goals/proposal-review.tsx:1-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L1-L436); [apps/web/src/modules/goals/goal-list.tsx:1-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L1-L243); [apps/web/src/modules/goals/goal-current-review.tsx:1-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-current-review.tsx#L1-L31); [apps/web/src/modules/goals/goal-progress-bar.ts:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts#L1-L14); [apps/web/src/modules/goals/types.ts:1-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/types.ts#L1-L116); [apps/web/src/modules/goals/public-api.ts:1-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/public-api.ts#L1-L3); [apps/web/src/modules/goals/index.ts:1-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/index.ts#L1-L6); [apps/web/src/modules/goals/goal-skin.css:1-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-skin.css#L1-L20)

## Interfaces and Dependencies

The component consumes these backend endpoints. Each mutating call sends CSRF headers.

| Contract | Method and path | Source |
|---|---|---|
| List goals | GET `/api/v1/goals` | `api.ts:13-13` |
| Read goal | GET `/api/v1/goals/{id}` | `api.ts:18-18` |
| Create goal | POST `/api/v1/goals` | `api.ts:44-44` |
| Update goal | PATCH `/api/v1/goals/{id}` | `api.ts:56-56` |
| Delete goal | DELETE `/api/v1/goals/{id}` | `api.ts:69-69` |
| Accept plan | POST `/api/v1/goals/{id}/accept-plan` | `api.ts:79-79` |

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13); [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18); [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44); [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56); [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69); [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

Plan acceptance is the main cross-step flow. The owner's confirmation passes the reviewed proposal to the server, and the receipt then refreshes the goal and task data.

```mermaid
sequenceDiagram
  participant U as "Owner"
  participant PR as "ProposalReview"
  participant PA as "usePlanAcceptance"
  participant API as "acceptPlan"
  participant BE as "POST accept-plan"
  U->>PR: "Click accept plan"
  PR->>PR: "Store confirmation snapshot"
  U->>PR: "Confirm in dialog"
  PR->>PA: "mutate goalId and proposal"
  PA->>API: "acceptPlan with CSRF token"
  API->>BE: "POST /api/v1/goals/id/accept-plan"
  BE-->>PA: "Receipt and goal"
  PA->>PR: "Set receipt, invalidate goals and tasks"
```

Sources: [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436); [apps/web/src/modules/goals/proposal-review.tsx:249-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L249-L279); [apps/web/src/modules/goals/api.ts:78-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L78-L87)

The component also uses the web app's `apiRequest` and `ApiError`, and reads the `taskGoal` translation namespace. Writes invalidate the `goals`, `tasks`, and `task` query keys.

Sources: [apps/web/src/modules/goals/api.ts:17-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L17-L19); [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316)

## Data and State

Goal data is loaded with React Query under the key `['goal', id]`. The detail view starts from the goal it was given as `initialData`, then fetches a live copy and records whether the owner was verified. `expectedRevision` tracks the revision sent with each write. It is updated only when no conflict is pending and no delete confirmation is open.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:326-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L366)

Writes update local state as follows:

- **Delete** sends `expected_revision` as a query parameter. On success it invalidates the `goals`, `tasks`, and `task` keys, removes the `['goal', id]` entry, and closes the dialog.
- **Milestone updates** send the milestones and `expected_revision` in a PATCH. On success they store the saved goal and set the new revision.
- **Form save** stores the saved goal, updates `expectedRevision`, and closes the editor.
- **Plan acceptance** stores the receipt, clears the confirmation, invalidates `goals` and `tasks`, and writes `result.goal` into the cache.

Sources: [apps/web/src/modules/goals/api.ts:67-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L67-L75); [apps/web/src/modules/goals/goal-detail.tsx:273-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L316); [apps/web/src/modules/goals/goal-detail.tsx:545-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L545-L549); [apps/web/src/modules/goals/proposal-review.tsx:249-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L249-L279)

Draft milestones are created client-side with a `uuid7` id, `task_id` set to null, and their order set from the list position. Milestones linked to a task are shown as read-only in the editor.

Sources: [apps/web/src/modules/goals/goal-form.tsx:327-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L327-L329); [apps/web/src/modules/goals/goal-form.tsx:24-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L24-L93)

## Error Handling

The UI validates input before sending it:

- Title is required and limited to 500 characters (`title-required`, `title-max-length`).
- Milestone titles are limited to 500 characters, and a goal can have at most 100 milestones.
- Manual progress must be between 0 and 100.
- A proposal task cannot have both `due_date` and `due_at`, and `due_at` must end in `Z` or a `±hh:mm` offset. Otherwise `InvalidDeadlinesAlert` is shown and acceptance is disabled.

Sources: [apps/web/src/modules/goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171); [apps/web/src/modules/goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55); [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87); [apps/web/src/modules/goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222); [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392); [apps/web/src/modules/goals/proposal-review.tsx:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L304-L309); [apps/web/src/modules/goals/proposal-review.tsx:328-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L328-L335)

Conflicts (HTTP 409) are detected from `ApiError`. The owner can reload the current goal with `refreshCurrentGoal`, which does not change any draft values. Acceptance requires that the proposal's `expected_revision` match the current goal revision. Otherwise the button shows a stale state and confirmation is blocked.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:355-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L375); [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435); [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144); [apps/web/src/modules/goals/proposal-review.tsx:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L147-L154)

Other guards:

- Form submission is blocked while a save is pending or when the title is empty.
- The confirmation dialog cannot be closed while acceptance is pending.
- The delete dialog is hidden from admin viewers.
- A receipt marked as already accepted is shown as a replay.
- Fetch errors are mapped to translation keys through `ownerFailureKey`.

Sources: [apps/web/src/modules/goals/goal-form.tsx:333-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L333-L435); [apps/web/src/modules/goals/goal-detail.tsx:567-571](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L567-L571); [apps/web/src/modules/goals/proposal-review.tsx:81-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L81-L96); [apps/web/src/modules/goals/proposal-review.tsx:160-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L160-L222)