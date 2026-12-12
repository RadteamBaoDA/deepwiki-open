# Open Questions

| Id | Kind | Subject | Question | Status |
|---|---|---|---|---|
| unk-capability_naming-1 | capability_naming | cap-fc749882 | Which business capability do the labels of cap-fc749882 describe?  | open |
| unk-capability_naming-2 | capability_naming | cap-9056fbe1 | Which business capability do the labels of cap-9056fbe1 describe?  | open |
| unk-capability_naming-3 | capability_naming | cap-d0941e68 | Which business capability do the labels of cap-d0941e68 describe?  | open |
| unk-entity_meaning-1 | entity_meaning | data.entity:account deletion operation |   | report_only |
| unk-entity_meaning-2 | entity_meaning | data.entity:Owner |   | report_only |
| unk-entity_meaning-3 | entity_meaning | data.entity:auth session |   | report_only |
| unk-entity_meaning-4 | entity_meaning | data.entity:google identity |   | report_only |
| unk-entity_meaning-5 | entity_meaning | data.entity:Goal |   | report_only |
| unk-orphan_entry-1 | orphan_entry | ui_action:call:DELETE /api/v1/goals/{} |   | report_only |
| unk-orphan_entry-2 | orphan_entry | ui_action:call:DELETE /api/v1/tasks/{} |   | report_only |
| unk-orphan_entry-3 | orphan_entry | ui_action:call:PATCH /api/v1/goals/{} |   | report_only |
| unk-orphan_entry-4 | orphan_entry | ui_action:call:PATCH /api/v1/tasks/{} |   | report_only |
| unk-orphan_entry-5 | orphan_entry | ui_action:call:POST /api/v1/goals |   | report_only |
| unk-orphan_entry-6 | orphan_entry | ui_action:call:POST /api/v1/goals/{}/accept-plan |   | report_only |
| unk-orphan_entry-7 | orphan_entry | ui_action:call:POST /api/v1/tasks |   | report_only |
| unk-orphan_entry-8 | orphan_entry | ui_action:call:PUT /api/v1/settings/preferences |   | report_only |
| unk-state_gap-1 | state_gap | Task.status:inbox |   | report_only |
| unk-state_gap-2 | state_gap | Task.status:todo |   | report_only |
| unk-state_gap-3 | state_gap | Task.status:in_progress |   | report_only |
| unk-state_gap-4 | state_gap | Task.status:blocked |   | report_only |
| unk-state_gap-5 | state_gap | Task.status:done |   | report_only |
| unk-state_gap-6 | state_gap | Task.status:cancelled |   | report_only |
| unk-state_gap-7 | state_gap | rule.state_transition:transition:account deletion operation:status_succeeded |   | report_only |
| unk-state_gap-8 | state_gap | rule.state_transition:transition:account deletion operation:phase_complete |   | report_only |
| unk-state_gap-9 | state_gap | rule.state_transition:account_deletion.status_running |   | report_only |
| unk-state_gap-10 | state_gap | rule.state_transition:delete task:deleted_at |   | report_only |
| unk-ui_only_permission-1 | ui_only_permission | auth.permission:auth.permission:edit-form:non-admin |   | report_only |
| unk-ui_only_permission-2 | ui_only_permission | auth.permission:auth.permission:delete-dialog:non-admin |   | report_only |
| unk-ui_only_permission-3 | ui_only_permission | auth.permission:administrator-task-completion |   | report_only |
| unk-rule_inconsistency-1 | rule_inconsistency | confirm:custom | Which value or layer is correct for confirm custom? [account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127) | open |
| unk-rule_inconsistency-2 | rule_inconsistency | confirmation:custom | Which value or layer is correct for confirmation custom? [account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158) | open |
| unk-rule_inconsistency-3 | rule_inconsistency | displayname:max | Which value or layer is correct for displayname max? [account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258) | open |
| unk-rule_inconsistency-4 | rule_inconsistency | dueat:pattern | Which value or layer is correct for dueat pattern? [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) | open |
| unk-rule_inconsistency-5 | rule_inconsistency | milestone:max_length | Which value or layer is correct for milestone max_length? [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) | open |
| unk-rule_inconsistency-6 | rule_inconsistency | milestones:max | Which value or layer is correct for milestones max? [goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) | open |
| unk-rule_inconsistency-7 | rule_inconsistency | next:min_length | Which value or layer is correct for next min_length? [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) | open |
| unk-rule_inconsistency-8 | rule_inconsistency | password:max_length | Which value or layer is correct for password max_length? [account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102) [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) | open |
| unk-rule_inconsistency-9 | rule_inconsistency | progress:range | Which value or layer is correct for progress range? [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [goals/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L47-L47) | open |
| unk-rule_inconsistency-10 | rule_inconsistency | tasks:custom | Which value or layer is correct for tasks custom? [goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306) | open |
| unk-rule_inconsistency-11 | rule_inconsistency | title:max_length | Which value or layer is correct for title max_length? [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18) | open |
| unk-rule_inconsistency-12 | rule_inconsistency | title:required | Which value or layer is correct for title required? [goals/goal-form.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L171-L171) [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) | open |
