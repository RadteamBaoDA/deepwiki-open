# Goal management with AI plan proposal review

## What It Is For

The feature lets users plan their goals with help from AI-generated plan proposals. [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256) [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317) [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415) [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317) [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317) [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89) [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535) [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239) [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217) [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229) [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226) [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58) [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95) [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238) Users can create, edit, list, and view their goals, and they can review the AI-generated plan proposals made for each goal. [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256) [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317) [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415) [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317) [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317) [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89) [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535) [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239) [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217) [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229) [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226) [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58) [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95) [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238) The only evidence is generic user interface actions, so that area is not described here beyond that limit. [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256) [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317) [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415) [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317) [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317) [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89) [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535) [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239) [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217) [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229) [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226) [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58) [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95) [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)

## Who Uses It

- actor-user [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256) [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317) [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415) [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317) [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317) [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89) [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535) [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239) [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217) [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229) [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226) [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58) [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95) [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-GOA-01 | UC-GOA-01 | query | User (not determined) [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) |
| UC-GOA-02 | UC-GOA-02 | query | User (not determined) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256) |
| UC-GOA-03 | UC-GOA-03 | query | User (not determined) [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317) |
| UC-GOA-04 | UC-GOA-04 | query | User (not determined) [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415) |
| UC-GOA-05 | UC-GOA-05 | query | User (not determined) [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-06 | UC-GOA-06 | query | User (not determined) [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317) |
| UC-GOA-07 | UC-GOA-07 | query | User (not determined) [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317) |
| UC-GOA-08 | UC-GOA-08 | query | User (not determined) [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89) |
| UC-GOA-09 | UC-GOA-09 | query | User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535) |
| UC-GOA-10 | UC-GOA-10 | query | User (not determined) [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239) |
| UC-GOA-11 | UC-GOA-11 | query | User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191) |
| UC-GOA-12 | UC-GOA-12 | query | User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) |
| UC-GOA-13 | UC-GOA-13 | query | User (not determined) [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217) |
| UC-GOA-14 | UC-GOA-14 | query | User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229) |
| UC-GOA-15 | UC-GOA-15 | query | User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226) |
| UC-GOA-16 | UC-GOA-16 | query | User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58) |
| UC-GOA-17 | UC-GOA-17 | query | User (not determined) [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74) |
| UC-GOA-18 | UC-GOA-18 | query | User (not determined) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95) |
| UC-GOA-19 | UC-GOA-19 | query | User (not determined) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95) |
| UC-GOA-20 | UC-GOA-20 | query | User (not determined) [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238) |

### UC-GOA-01: UC-GOA-01

#### Summary

- Id: UC-GOA-01 [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)
- Goal: not stated [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)
- Actors: User (not determined) [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)
- Trigger: — on AcceptPlanButton.onClick [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)
- Confidence: confirmed [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)

#### Main Flow

1. User (not determined) opens AcceptPlanButton.onClick. [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)

#### Screens

- AcceptPlanButton.onClick [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416)



### UC-GOA-02: UC-GOA-02

#### Summary

- Id: UC-GOA-02 [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)
- Goal: not stated [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)
- Actors: User (not determined) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)
- Trigger: — on DeleteTaskDialog.confirm [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)
- Confidence: confirmed [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

#### Preconditions

- The action is enabled only when: !ownerVerified \|\| busy \|\| !intentMatches. [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

#### Main Flow

1. User (not determined) opens DeleteTaskDialog.confirm. [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

#### Business Rules

- None found in code. [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

#### Screens

- DeleteTaskDialog.confirm [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)



### UC-GOA-03: UC-GOA-03

#### Summary

- Id: UC-GOA-03 [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)
- Goal: not stated [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)
- Actors: User (not determined) [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)
- Trigger: — on accept plan [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)
- Confidence: confirmed [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)

#### Main Flow

1. User (not determined) opens accept plan. [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)

#### Screens

- accept plan [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317)



### UC-GOA-04: UC-GOA-04

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-GOA-04 [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)
- Goal: not stated [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)
- Trigger: — on action.addMilestone [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)
- Confidence: inferred [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)

#### Main Flow

1. User (not determined) opens action.addMilestone. [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)

#### Business Rules

- BR-GOA-01: milestones must be at most 100. [modules/goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392)

#### Screens

- action.addMilestone [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415)



### UC-GOA-05: UC-GOA-05

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-GOA-05 [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
- Goal: not stated [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
- Trigger: — on action.refreshCurrentGoal [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
- Confidence: inferred [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

#### Main Flow

1. User (not determined) opens action.refreshCurrentGoal. [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
2. The system checks that exc allows the action (exc is TaskMissing; exc is task conflict; exc is ValueError). [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "". [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47)
- If the condition is not met, the system shows "". [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55)
- If the condition is not met, the system shows "". [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)
- If the request fails, the system shows "". [apps/web/src/modules/goals/goal-form.tsx:383-383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L383-L383)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

#### Business Rules

- BR-GOA-02: The condition of this rule could not be worded in business terms. [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55)
- BR-GOA-03: The condition of this rule could not be worded in business terms. [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47)
- BR-GOA-04: The condition of this rule could not be worded in business terms. [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)

#### Screens

- action.refreshCurrentGoal [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)



### UC-GOA-06: UC-GOA-06

#### Summary

- Id: UC-GOA-06 [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)
- Goal: not stated [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)
- Trigger: — on action:cancel [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)
- Confidence: confirmed [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)

#### Main Flow

1. User (not determined) opens action:cancel. [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)

#### Screens

- action:cancel [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317)



### UC-GOA-07: UC-GOA-07

#### Summary

- Id: UC-GOA-07 [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)
- Goal: not stated [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)
- Actors: User (not determined) [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)
- Trigger: — on action:on cancel [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)
- Confidence: confirmed [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)

#### Main Flow

1. User (not determined) opens action:on cancel. [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)

#### Business Rules

- None found in code. [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)

#### Screens

- action:on cancel [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317)



### UC-GOA-08: UC-GOA-08

#### Summary

- Id: UC-GOA-08 [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)
- Goal: not stated [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)
- Trigger: — on add milestone [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)
- Confidence: confirmed [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)

#### Preconditions

- The action is enabled only when: !newMilestone.trim() \|\| milestones.length &gt;= 100. [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)

#### Main Flow

1. User (not determined) opens add milestone. [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)

#### Screens

- add milestone [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89)



### UC-GOA-09: UC-GOA-09

#### Summary

- Id: UC-GOA-09 [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)
- Goal: not stated [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)
- Trigger: — on liveGoal.refetch [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)
- Confidence: confirmed [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)

#### Preconditions

- The action is enabled only when: !liveGoal.isFetching. [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)

#### Main Flow

1. User (not determined) opens liveGoal.refetch. [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)

#### Screens

- liveGoal.refetch [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535)



### UC-GOA-10: UC-GOA-10

#### Summary

- Id: UC-GOA-10 [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)
- Goal: not stated [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)
- Trigger: — on load next owner page [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)
- Confidence: confirmed [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)

#### Preconditions

- The action is enabled only when: canAdvance && !boundedIds.length. [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)
- The action is enabled only when: canAdvance && !boundedIds.length. [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)

#### Main Flow

1. User (not determined) opens load next owner page. [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)

#### Screens

- load next owner page [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239)



### UC-GOA-11: UC-GOA-11

#### Summary

- Id: UC-GOA-11 [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)
- Goal: not stated [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)
- Trigger: — on onClose [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)
- Confidence: confirmed [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)

#### Main Flow

1. User (not determined) opens onClose. [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)

#### Screens

- onClose [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191)



### UC-GOA-12: UC-GOA-12

#### Summary

- Id: UC-GOA-12 [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)
- Goal: not stated [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)
- Trigger: — on on confirm [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)
- Confidence: confirmed [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)

#### Preconditions

- The action is enabled only when: disabledConfirm \|\| writesPending \|\| !deleteIntent \|\| deleteIntent.id !== current?.id. [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)
- The action is enabled only when: ownerVerified && !writeReviewRequired. [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)
- The action is enabled only when: !pending && confirmation ready(confirmation, goalId, ownerVerified, current). [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)

#### Main Flow

1. User (not determined) opens on confirm. [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)

#### Screens

- on confirm [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)



### UC-GOA-13: UC-GOA-13

#### Summary

- Id: UC-GOA-13 [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)
- Goal: not stated [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)
- Trigger: — on onCreateGoal [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)
- Confidence: confirmed [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)

#### Preconditions

- The action is enabled only when: onCreateGoal. [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)

#### Main Flow

1. User (not determined) opens onCreateGoal. [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)

#### Screens

- onCreateGoal [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217)



### UC-GOA-14: UC-GOA-14

#### Summary

- Id: UC-GOA-14 [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)
- Goal: not stated [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)
- Trigger: — on onDelete [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)
- Confidence: confirmed [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)

#### Preconditions

- The action is enabled only when: disabled. [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)

#### Main Flow

1. User (not determined) opens onDelete. [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)

#### Screens

- onDelete [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229)



### UC-GOA-15: UC-GOA-15

#### Summary

- Id: UC-GOA-15 [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)
- Goal: not stated [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)
- Trigger: — on onEdit [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)
- Confidence: confirmed [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)

#### Preconditions

- The action is enabled only when: disabled. [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)

#### Main Flow

1. User (not determined) opens onEdit. [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)

#### Screens

- onEdit [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226)



### UC-GOA-16: UC-GOA-16

#### Summary

- Id: UC-GOA-16 [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)
- Goal: not stated [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)
- Trigger: — on onOpenTask [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)
- Confidence: confirmed [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)

#### Main Flow

1. User (not determined) opens onOpenTask. [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)

#### Screens

- onOpenTask [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)



### UC-GOA-17: UC-GOA-17

#### Summary

- Id: UC-GOA-17 [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)
- Goal: not stated [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)
- Trigger: — on remove [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)
- Confidence: confirmed [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)

#### Main Flow

1. User (not determined) opens remove. [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)

#### Screens

- remove [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74)



### UC-GOA-18: UC-GOA-18

#### Summary

- Id: UC-GOA-18 [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- Goal: not stated [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- Actors: User (not determined) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- Trigger: — on retry [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- Confidence: confirmed [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Preconditions

- The action is enabled only when: !query.isFetching. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- The action is enabled only when: query.data?.status !== 'succeeded'. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Main Flow

1. User (not determined) opens retry. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Business Rules

- None found in code. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Screens

- retry [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)



### UC-GOA-19: UC-GOA-19

#### Summary

- Id: UC-GOA-19 [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- Goal: not stated [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- Actors: User (not determined) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- Trigger: — on screen:account deletion status [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- Confidence: confirmed [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Preconditions

- The action is enabled only when: !query.isFetching. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)
- The action is enabled only when: query.data?.status !== 'succeeded'. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Main Flow

1. User (not determined) opens screen:account deletion status. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Business Rules

- None found in code. [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

#### Screens

- screen:account deletion status [apps/web/src/modules/account/deletion-status.tsx:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L35-L45)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)



### UC-GOA-20: UC-GOA-20

#### Summary

- Id: UC-GOA-20 [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)
- Goal: not stated [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)
- Actors: User (not determined) [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)
- Trigger: — on setActivePage [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)
- Confidence: confirmed [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)

#### Preconditions

- No precondition found in code. [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)

#### Main Flow

1. User (not determined) opens setActivePage. [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)

#### Alternative and Exception Flows

- No exception found in code. [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)

#### Postconditions

- No change to data or messages found in code. [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)

#### Business Rules

- None found in code. [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)

#### Screens

- setActivePage [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)

#### Test Scenarios

- [Test Scenarios: Goal management with AI plan proposal review](fn-tests--cap-7527f065) [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238)



## Screens

| Screen | Route |
|---|---|
| AcceptPlanButton.onClick  | — |
| DeleteTaskDialog.confirm  | — |
| accept plan  | — |
| action.addMilestone  | — |
| action.refreshCurrentGoal  | — |
| action:cancel  | — |
| action:on cancel  | — |
| add milestone  | — |
| liveGoal.refetch  | — |
| load next owner page  | — |
| onClose  | — |
| on confirm  | — |
| onCreateGoal  | — |
| onDelete  | — |
| onEdit  | — |
| onOpenTask  | — |
| remove  | — |
| retry  | — |
| screen:account deletion status [apps/web/src/modules/account/deletion-status.tsx:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L35-L45) | — |
| setActivePage  | — |

## Rules

The business rules of this feature are listed in [Business Rules: Goal management with AI plan proposal review](fn-rules--cap-7527f065) [modules/goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392) [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60).

## Traceability

| Use case | Code |
|---|---|
| UC-GOA-01 | — [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) |
| UC-GOA-02 | — [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256) |
| UC-GOA-03 | — [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317) |
| UC-GOA-04 | — [apps/web/src/modules/goals/goal-form.tsx:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L415-L415) |
| UC-GOA-05 | — [apps/web/src/modules/goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-06 | — [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317) |
| UC-GOA-07 | — [apps/web/src/modules/tasks/task-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L315-L317) |
| UC-GOA-08 | — [apps/web/src/modules/goals/goal-form.tsx:87-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L89) |
| UC-GOA-09 | — [apps/web/src/modules/goals/goal-detail.tsx:533-535](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L533-L535) |
| UC-GOA-10 | — [apps/web/src/modules/goals/goal-list.tsx:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L239-L239) |
| UC-GOA-11 | — [apps/web/src/modules/goals/goal-detail.tsx:189-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L189-L191) |
| UC-GOA-12 | — [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) |
| UC-GOA-13 | — [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217) |
| UC-GOA-14 | — [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229) |
| UC-GOA-15 | — [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226) |
| UC-GOA-16 | — [apps/web/src/modules/goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58) |
| UC-GOA-17 | — [apps/web/src/modules/goals/goal-form.tsx:67-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L67-L74) |
| UC-GOA-18 | — [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95) |
| UC-GOA-19 | — [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95) |
| UC-GOA-20 | — [apps/web/src/modules/goals/goal-list.tsx:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L238-L238) |
