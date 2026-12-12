# UC-AUT2-07: Record browser job event

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT2-07 [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)
- Goal: Record an external client's event for a browser read job so that the job's progress and remote heavy-operation guard stay consistent. [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)
- Actors: External client [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)
- Trigger: POST /api/v1/browser-control/jobs/{job_id}/event [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)
- Side effects (conditional): RemoteHeavyGuard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)
- Confidence: inferred [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)

## Preconditions

- BrowserReadJob status is one of: queued. [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)

## Main Flow

1. The external client sends a browser job event for a specific job. [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)
2. The system checks that the browser request arguments and identifiers meet their required formats and limits, including max pages between 1 and 3. [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44)
3. The system checks that the request does not break this rule: A valid workspace ID is required; A valid workspace owner is required. [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44)
4. The system reads the sign-in session, the user account, and the remote heavy guard. [auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system may create a new remote heavy guard record. [heavy_work/remote.py:74-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L74-L82)
6. The system sets the remote heavy guard to active. [heavy_work/remote.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L80-L80)
7. The system updates the browser read job. [tools/browser_control.py:247-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L247-L249)
8. BrowserReadJob changes from queued to running. [tools/browser_control.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L248-L248)
9. The system reads the remote heavy guard again to confirm its state. [heavy_work/remote.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L110-L110)

## Alternative and Exception Flows

- If the workspace ID is not a valid identifier, the request fails with "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive whole number, the request fails with "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not a positive whole number, the request fails with "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If only one of the source identity or source generation is supplied, the request fails with "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is not a valid identifier or the source generation is not a positive whole number, the request fails with "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Browser job was already claimed". [tools/browser_control.py:220-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L220-L230)
- If the condition is not met, the system shows "Browser network capability is unverified". [tools/browser_control.py:231-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L231-L232)
- If the condition is not met, the system shows "Browser job authority was revoked". [tools/browser_control.py:233-236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L233-L236)
- If the service instance, remote job, or nonce hash differs from the recorded remote heavy operation, the change fails with "Remote heavy operation identity conflict". [heavy_work/remote.py:83-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L83-L88)
- If the browser job max pages value is outside the allowed range, the request fails with "Browser request arguments are invalid". [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- Internal checks: BR-GEN-1560, BR-GEN-1756, BR-GEN-2255, BR-GEN-2457, BR-GEN-2841, BR-GEN-3121, BR-GEN-3137, BR-GEN-905 [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)

## Postconditions

- The system may create a new remote heavy guard record. [heavy_work/remote.py:74-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L74-L82)
- The system sets the remote heavy guard to active. [heavy_work/remote.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L80-L80)
- The system updates the browser read job. [tools/browser_control.py:247-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L247-L249)
- BrowserReadJob changes from queued to running. [tools/browser_control.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L248-L248)

## Business Rules

- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-AUT-188: The condition of this rule could not be worded in business terms. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-AUT2-01: Browser control event actual pages has a value limit [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48)
- BR-AUT2-02: Browser control event claim generation must be at least 1 [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44)
- BR-AUT2-05: Browser control event request ordinal has a value limit [tools/browser_control.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L46-L46)
- BR-AUT2-06: Browser control event result hash must match the required format [tools/browser_control.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L50-L50)
- BR-AUT2-16: Rejected with "Browser network capability is unverified" [tools/browser_control.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L260-L261) [tools/browser_control.py:231-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L231-L232)
- BR-AUT2-27: Rejected with "Remote heavy operation identity conflict" when the service instance, remote job, or nonce hash differs from the stored remote heavy operation identity [heavy_work/remote.py:83-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L83-L88)
- BR-AUT2-28: Rejected with "Browser job was already claimed" [tools/browser_control.py:220-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L220-L230)
- BR-AUT2-29: Rejected with "Browser job authority was revoked" when the browser job authority is not valid [tools/browser_control.py:233-236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L233-L236)
- BR-AUT2-35: BrowserReadJob can change from queued to running. [tools/browser_control.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L248-L248)
- BR-AUT2-36: RemoteHeavyGuard can change from any state to active. [heavy_work/remote.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L80-L80)
- BR-CONN-70: The condition of this rule could not be worded in business terms. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1560: Rejected with "An explicit Agents workspace scope is required" when the scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3121: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace enabled flag is not a boolean [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3601: The condition of this rule could not be worded in business terms. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-368: Max pages must be between 1 and 3 [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367)
- BR-GEN-371: Max pages must be between 1 and 3 [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367)
- BR-GEN-374: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-586: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-GEN-626: Row terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GEN-667: Browser job tool slot has a value limit [_public/budget.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/budget.py#L114-L114) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GOA-04: Row citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-150: The condition of this rule could not be worded in business terms. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-OWN-25: Fence source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)
- BR-REP-349: The condition of this rule could not be worded in business terms. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and AI Assistant](fn-tests--cap-262f19d2) [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)

## Traceability

| Item | Code |
|---|---|
| S1 | `browser_control_event` [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
| S2 | — [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44) [tools/browser_control.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L46-L46) [tools/browser_control.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L50-L50) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56) [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) |
| S3 | — [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44) [tools/browser_control.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L46-L46) [tools/browser_control.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L50-L50) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) |
| S4 | `revalidate_account_session` [auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [heavy_work/remote.py:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L72-L72) |
| S5 | `register_remote_heavy_in_uow` [heavy_work/remote.py:74-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L74-L82) |
| S6 | `register_remote_heavy_in_uow` [heavy_work/remote.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L80-L80) |
| S7 | `_event_register` [tools/browser_control.py:247-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L247-L249) |
| S8 | `_event_register` [tools/browser_control.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L248-L248) |
| S9 | `get_remote_heavy_guard` [heavy_work/remote.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L110-L110) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E4 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E5 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E6 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E7 | `_event_register` [tools/browser_control.py:220-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L220-L230) |
| E8 | `_event_register` [tools/browser_control.py:231-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L231-L232) |
| E9 | `_event_register` [tools/browser_control.py:233-236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L233-L236) |
| E10 | `register_remote_heavy_in_uow` [heavy_work/remote.py:83-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L83-L88) |
| E11 | — [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) |
| UC-AUT2-07 | `browser_control_event` [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
