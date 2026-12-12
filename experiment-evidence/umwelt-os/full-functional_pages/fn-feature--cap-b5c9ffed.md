# Manage owner account, settings and data connectors

## What It Is For

This feature lets owners manage their own account, their preferences, and the data connectors that feed the platform. Owners can sign in and link a Google account, and unlinking that account removes the linked identity. [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36) [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) Owners manage their preferences there, and external clients can read those preferences. [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71) An external client can preview an account deletion before it proceeds. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) A background process removes account deletion requests on a thirty-second schedule, and a timer recovers pending deletions at the same interval. [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36) [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) Onboarding settings are available to an external client only after the account, session, and multi-workspace checks have passed. [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) Owners can test whether a configured model role is reachable under current privacy and capacity rules, and the test never reveals credential material. [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) Draft workflow service connections are tested with a required credential check. [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483) Descriptions are limited to 500 characters, prompts must contain at least one character, the maximum token count must be between 1 and 8192, and roles must follow the required format. [chat/todos.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L51-L51) [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157) Cloudflare account identifiers must be 32 hexadecimal characters. [settings/viz-router-card.tsx:254-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L254-L265) [settings/viz-router-card.tsx:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L94-L94) For data connectors, owners can request a bounded and safely validated crawl of a web page for an agent to read. [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) They can also preview an RSS feed, which is returned only within set size limits. [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

## Who Uses It

- browser.owner_principal
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-ACC-08 | Preview account deletion | command | External client [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-ACC-03 | Read account deletion progress | command | External client [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| UC-ACC-10 | Serve proxied media to an external client | command | External client [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) |
| UC-ACC-11 | Serve validated map tile images to external clients | command | External client [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) |
| UC-ACC-13 | Retrieve onboarding settings for an external client | command | External client [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) |
| UC-ACC-12 | GET /api/v1/settings/preferences | command | External client [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71) |
| UC-ACC-04 | Request a bounded web crawl for an agent read | command | External client [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) |
| UC-ACC-05 | Preview an RSS feed for an external client | command | External client [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) |
| UC-ACC-06 | [Unlink Google account](fn-uc--UC-ACC-06) | command | External client [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-ACC-09 | [Test a configured model role](fn-uc--UC-ACC-09) | command | External client [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |
| UC-ACC-14 | Delete account deletion requests on a timer | command | Timer [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| UC-ACC-19 | Test draft workflow service connection | command | Any authenticated user [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483) |
| UC-ACC-01 | Edit system prompts in workspace settings | command | Any authenticated user [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87) |
| UC-ACC-07 | [Update a chat to-do item](fn-uc--UC-ACC-07) | command | Any authenticated user [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) |
| UC-ACC-02 | Accept Account Deletion Request | command | require account write [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
| UC-ACC-17 | Browse OpenRouter model catalog | command | Any authenticated user [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794) |
| UC-ACC-18 | Test AI model | command | Any authenticated user [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) |
| UC-ACC-15 | [Replace chat to-do list](fn-uc--UC-ACC-15) | command | Any authenticated user [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) |
| UC-ACC-16 | [Save onboarding step progress](fn-uc--UC-ACC-16) | command | Any authenticated user [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) |
| UC-ACC-20 | Save user preferences | command | Any authenticated user [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |
| UC-ACC-21 | View/Search chat todo | query | Any authenticated user [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36) |

### UC-ACC-08: Preview account deletion

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-08 [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Goal: External client calls GET /api/v1/auth/account/deletion-preview. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Actors: External client [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Trigger: GET /api/v1/auth/account/deletion-preview [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)
- Confidence: inferred [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

#### Preconditions

- Requires account. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

#### Main Flow

1. The external client requests a preview of the account deletion. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

#### Business Rules

- BR-ACC-07: Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ACC-03: Read account deletion progress

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-03 [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Goal: The system checks that the request does not break this rule: invariant violated: token must not be None. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Actors: External client [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Trigger: GET /api/v1/auth/account/deletion-status [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Confidence: inferred [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

#### Main Flow

1. The external client requests the progress of an account deletion. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
2. The system checks that the request does not break this rule: deletion_receipt_unavailable. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
3. The system checks that the receipt token is present before it calculates how long the progress information may be cached. [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (http exception). [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
- If the condition is not met, the system shows "invariant violated: token must not be None". [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

#### Business Rules

- BR-ACC-07: Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)
- BR-ACC-49: Rejected when the operation is missing (code deletion_receipt_unavailable) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
- BR-ACC-60: Rejected with "invariant violated: token must not be None" when the token is None and the state is None [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)



### UC-ACC-10: Serve proxied media to an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-10 [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Goal: An external client obtains allowlisted remote media through a signed, expiring, and size-limited proxy request that is refused when any check fails. [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Actors: External client [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Trigger: GET /api/v1/media/proxy [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Confidence: inferred [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)

#### Preconditions

- Requires budget, workspace read. [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)

#### Main Flow

1. The external client sends a request to fetch proxied media. [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
2. The system checks the entered data (Id must match the required format; Token must be at most 256 characters long; Src must match the required format; Protocol must pass its custom check; Hostname must pass its custom check; Token must be at most 2048 characters long; Telegram token is invalid). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
3. The system checks that the token's bound subject matches the requesting subject and rejects the token with "bad_token" if it does not. [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
4. The system checks that the request does not break this rule: expired. [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176)
5. The system checks that a positive actor ID is present for the requesting user. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
6. The system converts the rating filter for the minimum rating condition by dividing the rating by 20. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

- If no signing secret is configured, the request is refused with a media error. [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60)
- If the bound claim is not a string or does not match the subject, the request is refused with a media error. [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
- If the condition is not met, the system shows "expired". [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176)
- If the URL is longer than 2048 characters or is not https, or its host is empty, an IP literal, localhost, a .local or .internal host, or a single-label host, or the URL contains userinfo, a port, a fragment or control characters, the request is refused with a media error. [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120)
- If the scheme is not https, or the host is neither on the proxy host list nor a search thumbnail CDN, or the URL contains userinfo, a port, a fragment or control characters, the request is refused with a media error. [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)
- If the actor ID is not an integer or is not positive, the outcome is "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the outcome is "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Remote widget media is disabled". [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- If the mode is neither catalog nor upcoming, the request fails with a value error. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- If the condition is not met, the request is rejected (media error). [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- If the declared content length exceeds the size limit, the request fails with a media error. [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- If the received body exceeds the size limit, the request fails with a media error. [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- If the token is invalid, the request fails with the validation message "Telegram token is invalid". [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74)

#### Business Rules

- BR-ACC-17: Rejected with "expired" when the current time, or the system time when none is given, is later than the expires value, so the state is expired [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176)
- BR-ACC-26: Rejected with "Remote widget media is disabled" when the privacy setting that allows widget remote media is not enabled, in the disabled state [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- BR-ACC-39: Rejected when the bound value is not a text string, or the subject does not match the bound claim (code bad_token) [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
- BR-DAS-02: Hostname must pass its custom check [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60)
- BR-DAS-10: Protocol must pass its custom check [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-1239: Rejected when a declared value consists only of digits and is greater than the limit (code too_large) [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- BR-GEN-1610: Rejected when the body exceeds the applicable size limit (code too_large) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- BR-GEN-1826: Rejected when the URL is longer than 2048 characters, or is not HTTPS, or has an empty host, an IP address literal, a localhost, .local, .internal or single-label host, or contains userinfo, a port, a fragment or control characters (code host_denied) [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120)
- BR-GEN-1899: The condition of this rule could not be worded in business terms. (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2350: Rejected when the response is unsuccessful, or its content type is not an acceptable type (code upstream_rejected) [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- BR-GEN-2363: Rejected when the secret is missing (code not_configured) [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60)
- BR-GEN-2542: Rejected when the scheme is not https, the host is neither in the proxy host list nor a search thumbnail CDN, or userinfo, a port, a fragment, or control characters are present (code host_denied) [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3652: The system calculates the outcome for media proxy requests, map tile requests, instance crawl requests, message creation, lookups and model listings as defined by this rule. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-608: Src must match the required format [components/rich-answer.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/components/rich-answer.tsx#L116-L116)
- BR-GEN-676: Telegram token is invalid [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74)
- BR-GEN-703: Page URL must pass its custom check [bridge/sandbox-functions.ts:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/sandbox-functions.ts#L80-L80)
- BR-GEN-704: Page URL must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)



### UC-ACC-11: Serve validated map tile images to external clients

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-11 [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Goal: Deliver a map tile image to an external client only after its coordinates, identity, membership, and size limits have been checked. [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Actors: External client [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Trigger: GET /api/v1/media/tile/{z}/{x}/{y} [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Confidence: inferred [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)

#### Preconditions

- Requires budget, workspace read. [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)

#### Main Flow

1. The external client requests a map tile by its zoom level, column, and row. [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
2. The system checks that the identifier has the required format and that the protocol and hostname pass their custom checks. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
3. The system checks that the zoom level, column, and row are valid tile coordinates. [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
4. The system checks that the actor ID is a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that the workspace is valid and that the membership role is valid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system converts the minimum rating into the rating threshold by dividing it by 20. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (media error). [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Remote widget media is disabled". [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- If the condition is not met, the request is rejected (value error). [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- If the condition is not met, the request is rejected (media error). [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- If the condition is not met, the request is rejected (media error). [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- If the condition is not met, the request is rejected (media error). [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)

#### Business Rules

- BR-ACC-26: Rejected with "Remote widget media is disabled" when the privacy setting that allows widget remote media is not enabled, in the disabled state [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- BR-ACC-37: Rejected when at least one tile coordinate is out of range: zoom is not between 0 and 19 inclusive, x is not from 0 up to but excluding 2 to the power of zoom, or y is not from 0 up to but excluding 2 to the power of zoom (code bad_tile) [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
- BR-DAS-02: Hostname must pass its custom check [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60)
- BR-DAS-10: Protocol must pass its custom check [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-1239: Rejected when a declared value consists only of digits and is greater than the limit (code too_large) [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- BR-GEN-1610: Rejected when the body exceeds the applicable size limit (code too_large) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- BR-GEN-1899: The condition of this rule could not be worded in business terms. (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2350: Rejected when the response is unsuccessful, or its content type is not an acceptable type (code upstream_rejected) [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3652: The system calculates the outcome for media proxy requests, map tile requests, instance crawl requests, message creation, lookups and model listings as defined by this rule. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-703: Page URL must pass its custom check [bridge/sandbox-functions.ts:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/sandbox-functions.ts#L80-L80)
- BR-GEN-704: Page URL must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)



### UC-ACC-13: Retrieve onboarding settings for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-13 [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)
- Goal: Let an authenticated external client read its onboarding settings only after the account, session and multi-workspace checks pass. [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)
- Actors: External client [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)
- Trigger: GET /api/v1/settings/onboarding [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)
- Confidence: inferred [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)

#### Preconditions

- Requires account. [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)

#### Main Flow

1. An external client sends a request to read its onboarding settings. [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)
2. The system checks that the account ID is at least 1 and that a session digest is provided. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
3. The system checks that the acting user ID is positive and that the multi-workspace feature flag is explicitly configured. [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229)
4. The system checks that the request does not break this rule: Explicit boolean multi-workspace gate is required. [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
5. The system reads Account Owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
6. The system checks that the account is authenticated. [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Positive actor and explicit configured feature flag are required". [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229)
- If the condition is not met, the system shows "Explicit boolean multi-workspace gate is required". [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- If the condition is not met, the system shows "Discover actor and workspace owner before account admission". [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- If the condition is not met, the system shows "Exact actor session must belong to the initial account set". [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)

#### Business Rules

- BR-ACC-20: Rejected with "Positive actor and explicit configured feature flag are required" when the actor user ID is not a positive integer or the multi-workspace setting is not a boolean [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1605: Rejected with "Exact actor session must belong to the initial account set" when more than 2 auth sessions are supplied, or any session reference is not an account session ref, or a reference's account ID is not among the allowed IDs, or the actor session is missing [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-3126: Rejected with "Discover actor and workspace owner before account admission" [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3150: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace setting is not a boolean value [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-901: Rejected with "Authentication required" when the account is None, in state None [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)



### UC-ACC-12: GET /api/v1/settings/preferences

#### Summary

- Id: UC-ACC-12 [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)
- Goal: External client calls GET /api/v1/settings/preferences. [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)
- Actors: External client [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)
- Trigger: GET /api/v1/settings/preferences [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)
- Confidence: confirmed [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)

#### Preconditions

- Requires account. [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)

#### Main Flow

1. External client calls GET /api/v1/settings/preferences. [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ACC-04: Request a bounded web crawl for an agent read

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-04 [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
- Goal: Let an external client request a bounded, safely validated crawl of a web page for an agent read. [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
- Actors: External client [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
- Trigger: POST /agent-reads/instance/crawl [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
- Confidence: inferred [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)

#### Main Flow

1. The external client submits a crawl request for an agent read. [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
2. The request is validated so that backend revision and connector revision are at least 1, source generation is at least 1, max depth is between 0 and 2, max pages is between 1 and 10 (and at most 3 where the packaged limit applies), timeout seconds is between 1 and 60, the mode matches the required format and passes its custom check, and the packaged collection wake timeout is within range. [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks that the request carries a valid shared bearer token before collecting. [connectors/crawl.py:853-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L853-L853)
4. The system checks that the URL uses only http or https and contains no embedded username or password. [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
5. The system resolves the URL host and checks that every resolved address is public. [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
6. When a minimum rating is given, the system divides it by 20 to set the lower rating bound for the query. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Only credential-free HTTP(S) URLs are allowed". [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- If the condition is not met, the system shows "URL resolves to a non-public address". [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- If the condition is not met, the system shows "Web URL has no host". [connectors/crawl.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L108-L109)
- If the condition is not met, the request is rejected (unsafe destination). [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- If the mode is not catalog or upcoming, the request fails with the value error hardcover_mode_required. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- If a redirect response carries no location, the request fails with the message Web redirect has no location. [connectors/crawl.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L149-L150)
- If the redirects continue past the allowed limit without a final response, the request fails with the message Web redirect limit exceeded. [connectors/crawl.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L153-L154)
- If no response is received from the web host, the request fails with the message Web response was not received. [connectors/crawl.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L155-L156)
- If the condition is not met, the system shows "_BROWSER_LIMIT_DETAIL". [connectors/crawl.py:169-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L169-L170)
- If the condition is not met, the system shows "_BROWSER_LIMIT_DETAIL". [connectors/crawl.py:174-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L174-L175)
- If the max pages argument is invalid, the request fails with the message Browser request arguments are invalid. [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- If the timeout seconds value is out of range, the request fails with the message Packaged collection wake timeout is out of range. [service/schemas.py:254-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L254-L254) [service/packaged.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L266-L267)

#### Business Rules

- BR-ACC-31: Rejected with "Web redirect limit exceeded" when the redirect-following loop finishes without a break, meaning the redirect limit was exceeded (states complete, completed) [connectors/crawl.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L153-L154)
- BR-ACC-42: Rejected with "Web redirect has no location" when no location is provided [connectors/crawl.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L149-L150)
- BR-ACC-45: Rejected with "Web URL has no host" when the crawl address has a host name present [connectors/crawl.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L108-L109)
- BR-ACC-51: Rejected with "Web response was not received" when the crawl response is None, with state None [connectors/crawl.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L155-L156)
- BR-ACC-66: Rejected with "_BROWSER_LIMIT_DETAIL" when the declared length exceeds the maximum byte limit minus the bytes already recorded in the state [connectors/crawl.py:169-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L169-L170)
- BR-ACC-67: Rejected with "_BROWSER_LIMIT_DETAIL" when the byte count exceeds the maximum byte limit [connectors/crawl.py:174-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L174-L175)
- BR-CON-03: Backend revision must be at least 1 [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33)
- BR-GEN-1899: The condition of this rule could not be worded in business terms. (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-1988: Rejected when the addresses are missing, or any address is not a public address (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-1989: Rejected with "URL resolves to a non-public address" when the addresses are missing, or any address is not a public address [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- BR-GEN-2524: Rejected with "Only credential-free HTTP(S) URLs are allowed" when the scheme is neither http nor https, the hostname is missing, or the URL contains a username or a password [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-3652: The system calculates the outcome for media proxy requests, map tile requests, instance crawl requests, message creation, lookups and model listings as defined by this rule. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-371: Max depth must be between 0 and 2 [service/schemas.py:1087-1087](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1087-L1087)
- BR-GEN-372: Max depth must be between 0 and 2 [service/schemas.py:1087-1087](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1087-L1087)
- BR-GEN-373: Max depth must be between 0 and 2 [service/schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L253-L253)
- BR-GEN-381: Max pages must be between 1 and 10 [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367)
- BR-GEN-382: Max pages must be between 1 and 10 [service/schemas.py:1086-1086](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1086-L1086)
- BR-GEN-383: Max pages must be between 1 and 10 [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367)
- BR-GEN-384: Max pages must be between 1 and 10 [service/schemas.py:1086-1086](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1086-L1086)
- BR-GEN-385: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-39: Backend revision must be at least 1 [service/schemas.py:1083-1083](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1083-L1083)
- BR-GEN-400: Search mode must pass its custom check [chat/ui_theme.py:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/ui_theme.py#L23-L23)
- BR-GEN-401: Search mode must match the required format [service/schemas.py:1085-1085](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1085-L1085)
- BR-GEN-591: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-595: Source generation must be at least 1 [service/schemas.py:1081-1081](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1081-L1081)
- BR-GEN-638: Timeout seconds must be between 1 and 60 [service/schemas.py:1088-1088](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1088-L1088)
- BR-GEN-639: Timeout seconds must be between 1 and 60 [service/schemas.py:1088-1088](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1088-L1088)
- BR-GEN-640: Packaged collection wake timeout is out of range [service/schemas.py:254-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L254-L254) [service/packaged.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L266-L267)
- BR-GEN-81: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-GEN-85: Connector revision must be at least 1 [service/schemas.py:1082-1082](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1082-L1082)
- BR-ING-30: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)



### UC-ACC-05: Preview an RSS feed for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-05 [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
- Goal: An external client receives a bounded preview of an RSS feed when its request passes authentication, safety, and size checks. [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
- Actors: External client [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
- Trigger: POST /agent-reads/instance/rss [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
- Confidence: inferred [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

> Note: flow may be incomplete [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

#### Main Flow

1. The external client sends a request to preview an RSS feed. [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
2. The system validates the cursor, which must be at most 4096 characters long, at most 512 characters long, at most 60 characters long, at most 1024 characters long, and at most 2048 characters long. [service/schemas.py:1072-1072](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1072-L1072) [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332)
3. The system checks that the request carries a valid shared bearer token. [connectors/crawl.py:875-875](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L875-L875)
4. The system checks that the request does not break this rule: A browser job is already running. [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85)
5. The system checks that the URL is a credential-free HTTP(S) URL. [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A browser job is already running". [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85)
- If the condition is not met, the system shows "Only credential-free HTTP(S) URLs are allowed". [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- If the condition is not met, the system shows "URL resolves to a non-public address". [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- If the RSS pagination exceeds the 25 MiB limit, the request fails with the message "RSS pagination exceeded the 25 MiB limit". [connectors/n8n.py:472-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L472-L473)
- The request is refused as an unsafe destination when no address is found or any resolved address is not public. [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- If the condition is not met, the request is rejected (provider payload error). [providers/news.py:301-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L301-L302)
- If the condition is not met, the request is rejected (provider payload error). [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- If the condition is not met, the request is rejected (provider payload error). [providers/news.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L310-L311)
- If the condition is not met, the request is rejected (provider payload error). [providers/news.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L313-L314)
- If the draft name is blank after trimming spaces, the operation fails with an error. [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- If the condition is not met, the request is rejected (error). [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)

#### Business Rules

- BR-ACC-16: Rejected when the lowercased input contains '&lt;!doctype' or '&lt;!entity' [providers/news.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L313-L314)
- BR-ACC-27: The condition of this rule could not be worded in business terms. [providers/news.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L310-L311)
- BR-ACC-38: Rejected when the body is not bytes or a bytearray, or the body is empty [providers/news.py:301-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L301-L302)
- BR-ACC-61: Rejected with "RSS pagination exceeded the 25 MiB limit" when the total bytes exceed the RSS maximum byte limit [connectors/n8n.py:472-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L472-L473) [connectors/n8n.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L501-L502)
- BR-GEN-118: Cursor must be between 1 and 512 characters long [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332) [news/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L103-L103)
- BR-GEN-119: Cursor must be between 1 and 512 characters long [service/schemas.py:1072-1072](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1072-L1072)
- BR-GEN-1614: Rejected when the body exceeds the configured maximum byte size [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368) [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304)
- BR-GEN-1988: Rejected when the addresses are missing, or any address is not a public address (code non_public_destination) [providers/rest.py:198-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L198-L199) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107)
- BR-GEN-1989: Rejected with "URL resolves to a non-public address" when the addresses are missing, or any address is not a public address [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- BR-GEN-2524: Rejected with "Only credential-free HTTP(S) URLs are allowed" when the scheme is neither http nor https, the hostname is missing, or the URL contains a username or a password [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-756: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-788: Rejected when the source type is missing or is 'manual' (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-GEN-874: Rejected with "A browser job is already running" [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85) [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

#### Open Questions

- flow may be incomplete [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ACC-14: Delete account deletion requests on a timer

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-14 [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Goal: Remove account deletion requests in the background on a thirty-second recurring schedule. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Actors: Timer [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Trigger: every thirty seconds [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Confidence: inferred [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

#### Main Flow

1. A timer starts this use case every thirty seconds. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
2. The system deletes the Account Deletion Request record. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)

#### Postconditions

- The system deletes the Account Deletion Request record. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)



### UC-ACC-19: Test draft workflow service connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-19 [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
- Goal: The system checks that the request does not break this rule: credential_required. [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
- Actors: Any authenticated user [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
- Trigger: Any authenticated user starts "Test draft workflow service connection" on N 8 n settings workspace [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
- Confidence: inferred [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)

#### Preconditions

- Requires workspace read, workspace write. [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)

#### Main Flow

1. The signed-in user chooses the draft-use button or starts a save from the workspace settings screen. [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request: the API key may be at most 4096 characters, the account ID must be at least 1, and a session digest is required. [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
5. The system confirms that a credential is available, either supplied in the request or stored for the same service address. [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the session or account cannot be verified, the system rejects the request with 'Authentication required'. [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If no credential is available, the system returns a connection result with the error 'credential_required'. [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512)

#### Business Rules

- BR-ACC-41: Rejected when no key is provided (code credential_required) [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864) [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-25: API key must be between 1 and 4096 characters long [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239) [settings/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L318-L318)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Screens

- N 8 n settings workspace [settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)



### UC-ACC-01: Edit system prompts in workspace settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-01 [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
- Goal: The system validates the request. [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
- Actors: Any authenticated user [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
- Trigger: Any authenticated user starts "Edit system prompts in workspace settings" on Settings prompts [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
- Confidence: inferred [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)

#### Preconditions

- Requires workspace read, workspace write. [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)

#### Main Flow

1. Any authenticated user chooses to start the system prompts workspace from the Settings prompts screen, where Cancel is also available. [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response is successful, and if it is not, it shows the failure events and the error from the response body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks the request so that prompts must be at least 1 character long, the account ID must be at least 1, and a session digest is required. [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the system prompts cannot be loaded, the user sees Could not load system prompts. [settings/system-prompts.tsx:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L103-L103)
- If the system prompts cannot be saved, the user sees Could not save system prompts. [settings/system-prompts.tsx:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L134-L134)
- If the system prompts cannot be loaded during a retry, the user sees Could not load system prompts. [settings/system-prompts.tsx:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L103-L103)
- If the system prompts cannot be saved during a retry, the user sees Could not save system prompts. [settings/system-prompts.tsx:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L134-L134)

#### Business Rules

- BR-ACC-06: Prompts must be at least 1 characters long [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Screens

- Settings prompts [prompts/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/prompts/page.tsx#L5-L5)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)



### UC-ACC-02: Accept Account Deletion Request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-02 [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)
- Goal: The system creates/deletes Account Deletion Request, Login Session. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)
- Actors: require account write [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)
- Trigger: require account write starts "Accept Account Deletion Request" on Shell dialogs [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)
- Side effects: Login Session [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)
- Confidence: inferred [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

#### Preconditions

- Only require account write can run this use case. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)
- Requires account write, get auth redis. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

#### Main Flow

1. require account write starts "accept account deletion Account Deletion Request" on Shell dialogs. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)
2. The system checks that the request does not break this rule: deletion_preview_required. [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101)
3. The system reads Login Session, Account Owner. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system checks that the request does not break this rule: Password is incorrect. [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110)
5. The system checks the account for blockers that would prevent deletion. [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)
6. The system creates the Account Deletion Request and removes the Login Session. [auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126) [auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If no receipt token is present with the request, the system rejects it with a http exception response. [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101)
- If too many authentication attempts are made from the same address or across all users, the system rejects the request with "Too many authentication attempts". [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- If the condition is not met, the system shows "Authentication required". [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- If the email identifier is longer than 320 characters, does not contain exactly one @ sign, or contains whitespace, the system rejects it with "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the actor ID is not a positive whole number, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "CSRF token is invalid". [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- If the CSRF signing secret is not configured, the system rejects the request with "CSRF protection is not configured". [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- If the entered password does not match the stored password, the system rejects the request with "Password is incorrect". [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110)
- If the account has deletion blockers, the system rejects the request with a http exception response that lists the blockers. [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)
- If a deletion operation already exists for this receipt, the system rejects the request with a http exception response. [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)
- If the condition is not met, the system shows "Deletion status unavailable". [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)
- If the user does not have the required role, the action is denied. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

#### Postconditions

- The system creates the Account Deletion Request and removes the Login Session. [auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126) [auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128)

#### Business Rules

- BR-ACC-07: Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)
- BR-ACC-21: Rejected when blockers exist for the account deletion request [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)
- BR-ACC-30: Rejected when an existing account deletion request is present (state: None) (code deletion_preview_required) [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)
- BR-ACC-52: Rejected with "Deletion status unavailable" when the response is not successful, with states status and unavailable [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)
- BR-ACC-59: Rejected when the token is None and the state is None (code deletion_preview_required) [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101)
- BR-ACC-65: Rejected with "Password is incorrect" when the supplied current password fails verification against the owner's stored password hash, while the owner is in state owner and acts in role owner [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1086: Rejected with "CSRF token is invalid" when the CSRF check applies and the token is invalid or does not match the stored session CSRF hash [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- BR-GEN-1386: Rejected when the expiry time is at or before now, or is later than now plus the CSRF maximum age in seconds [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2035: Rejected when the cookie is missing or the submitted value is missing [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2362: Rejected with "CSRF protection is not configured" when the secret is missing [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2580: Rejected with "Too many authentication attempts" [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-994: Rejected with "Authentication required" [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)

#### Screens

- Shell dialogs [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)



### UC-ACC-17: Browse OpenRouter model catalog

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-17 [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
- Goal: An authenticated user can list OpenRouter models through a checked, bounded request that only proceeds when the workspace, credential, network and session identity are valid. [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
- Actors: Any authenticated user [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
- Trigger: Any authenticated user starts "Browse OpenRouter model catalog" on the screen [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
- Confidence: inferred [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)

> Note: flow may be incomplete [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)

#### Main Flow

1. Any authenticated user starts browsing the OpenRouter catalog. [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the requested limit is at least 1. [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345)
4. The system checks that a credential is available for the OpenRouter request. [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864)
5. The system checks that the gateway address is configured so the outbound network request is allowed. [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867)
6. The system checks that the account id is at least 1 and that a session digest is present. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the request is rejected (credential required). [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864)
- If the condition is not met, the request is rejected (network denied). [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the model gateway is not configured or has no API key, the request fails with "Model gateway is not configured". [model_gateway/client.py:1029-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1029-L1030)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)

#### Business Rules

- BR-ACC-04: Items shown must be between 1 and 100 [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345)
- BR-ACC-14: Total count has a value limit [settings/openrouter_models.py:223-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py#L223-L223)
- BR-ACC-25: Rejected when the gateway base URL is missing (None) (code network_denied) [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867)
- BR-ACC-40: Rejected when the value is not text or has more than 32 characters [settings/openrouter_models.py:152-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/openrouter_models.py#L152-L153)
- BR-ACC-41: Rejected when no key is provided (code credential_required) [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864) [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512)
- BR-ACC-58: Rejected with "Model gateway is not configured" when the base URL is missing or no API key is provided, while the request state is None [model_gateway/client.py:1029-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1029-L1030)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-989: Rejected with "Model capacity is unavailable" when the lease acquisition wait runs out before a lease is obtained, leaving the state unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)

#### Open Questions

- flow may be incomplete [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ACC-18: Test AI model

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-18 [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
- Goal: An authenticated user checks whether a configured AI model responds, and the result is recorded for the workspace. [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
- Actors: Any authenticated user [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
- Trigger: Any authenticated user starts "Test AI model" on the screen [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
- Confidence: inferred [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)

#### Preconditions

- Requires budget, workspace write. [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)

#### Main Flow

1. Any authenticated user starts an AI model test. [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
2. The system checks the test request: the model must be between 1 and 256 characters, the provider id between 1 and 64 characters, the account id at least 1, a session digest must be present, the gateway identity must match the required format, requested dimensions must stay within the value limit, a draft gateway credential must be entered when no local gateway is used, and the probe must be allowed by privacy policy; a model type without a test slot is marked "untestable". [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825) [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238)
3. The system sends a JSON POST request to the background model test or the chat model test endpoint to probe the model. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "untestable". [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825)
- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If neither a draft gateway credential nor a local gateway is available, the test stops with the message "Enter the draft gateway credential to probe". [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492)
- If the test result cannot be saved, the system reports "Test result could not be stored". [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)

#### Postconditions

- The system sends a JSON POST request to the background model test or the chat model test endpoint to probe the model. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)

#### Business Rules

- BR-ACC-15: Rejected with "untestable" when a slot is present [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1030: Rejected with "Probe denied by privacy policy" when the capability is embeddings or reranking and policy does not allow embeddings (state denied) [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490)
- BR-GEN-1031: Rejected with "Probe denied by privacy policy" when the capability is neither embeddings nor reranking and policy does not allow reasoning (state denied) [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2036: Rejected with "Enter the draft gateway credential to probe" when no credential is provided and the connection is not local [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2793: Rejected with "Test result could not be stored" when the AI model test record cannot be found [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)
- BR-GEN-402: Model must be between 1 and 200 characters long [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)
- BR-GEN-403: Model must be between 1 and 200 characters long [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90)
- BR-GEN-488: Provider id must be between 1 and 32 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
- BR-GEN-490: Provider id must be between 1 and 32 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
- BR-GEN-538: Requested dimensions has a value limit [model_gateway/schemas.py:245-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L245-L245)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)



### UC-ACC-20: Save user preferences

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-20 [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
- Goal: The system validates the request. [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
- Actors: Any authenticated user [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
- Trigger: Any authenticated user submits User settings [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
- Confidence: inferred [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

#### Preconditions

- Requires account write. [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

#### Main Flow

1. Any authenticated user submits the preferences save from the User settings screen. [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The request is validated by rejecting control characters or names over 80 characters, requiring a display name of at most 200 characters, an expected revision of at least 1, a timezone that is a valid IANA timezone of 1 to 100 characters, an account id of at least 1, and a session digest. [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-144: Reject control characters or names over 80 characters [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-184: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-643: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-645: Time zone must be between 1 and 64 characters long [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GOA-24: Time zone must be between 1 and 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-OWN-03: Your name (optional) must be at most 200 characters long [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)

#### Screens

- User settings [account/preferences-dialog.tsx:88-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L88-L104)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)



### UC-ACC-21: View/Search chat todo

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ACC-21 [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)
- Goal: not stated [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)
- Actors: Any authenticated user [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)
- Trigger: Any authenticated user chooses "Show tasks" on Todos panel [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)
- Confidence: inferred [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)

#### Main Flow

1. Any authenticated user opens Todos panel and chooses "Show tasks". [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads Account Owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33)
- If the condition is not met, the system shows "Conversation not found". [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116)

#### Business Rules

- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1138: Rejected with "Workspace not found" when the request context is None, with state None [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404)
- BR-GEN-1152: Rejected with "Conversation not found" when the conversation is None, with state None [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) [chat/routes.py:917-918](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L917-L918)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

#### Screens

- Todos panel [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)

#### Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)



## Screens

| Screen | Route |
|---|---|
| N 8 n settings workspace [settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555) | — |
| User settings [account/preferences-dialog.tsx:88-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L88-L104) | — |
| Shell dialogs  | — |
| Todo item  | — |
| Todos panel  | — |
| Onboarding page [settings/onboarding-page.tsx:476-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-page.tsx#L476-L577) | — |
| Settings prompts [prompts/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/prompts/page.tsx#L5-L5) | — |
| Use todo actions add  | — |

## Data

- Account Deletion Request [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)
- Login Session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- Chat To-do Item [chat/models.py:357-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L357-L398)
- OnboardingStateRecord 
- Account Owner [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- identity 

## Rules

The business rules of this feature are listed in [Business Rules: Manage owner account, settings and data connectors](fn-rules--cap-b5c9ffed) [settings/viz-router-card.tsx:254-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L254-L265) [settings/viz-router-card.tsx:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L94-L94).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-2 | Which business capability do the labels of cap-b5c9ffed describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-ACC-08 | `preview_account_deletion` [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-ACC-03 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| UC-ACC-10 | `proxy_media` [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) |
| UC-ACC-11 | `proxy_tile` [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) |
| UC-ACC-13 | `read_progress` [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) |
| UC-ACC-12 | `read_owner_preferences` [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71) |
| UC-ACC-04 | `collect` [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) |
| UC-ACC-05 | `collect_rss` [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) |
| UC-ACC-06 | `google_unlink` [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-ACC-09 | `probe_model` [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |
| UC-ACC-14 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| UC-ACC-19 | `useN8nDraft` [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483) [settings/n8n-settings.tsx:461-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L461-L462) |
| UC-ACC-01 | `SystemPromptsWorkspace` [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87) |
| UC-ACC-07 | `patchTodo` [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) |
| UC-ACC-02 | `acceptAccountDeletion` [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
| UC-ACC-17 | `useAiDiscovery.browseOpenRouter` [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794) |
| UC-ACC-18 | `useAiModelTest` [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L851-L851) |
| UC-ACC-15 | `replaceTodos` [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) |
| UC-ACC-16 | `saveOnboardingStep` [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) |
| UC-ACC-20 | `usePreferencesSave` [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |
| UC-ACC-21 | — [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36) |
