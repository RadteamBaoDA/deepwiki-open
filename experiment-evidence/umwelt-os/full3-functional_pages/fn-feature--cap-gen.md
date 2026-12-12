# General functions

## What It Is For

The General functions feature works as a set of input checks that keep requests within valid limits before the rest of the system acts on them. [events/replay.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L89-L90) [events/replay.py:91-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L91-L92) - **Count limits:** A requested count must fall between 1 and 1,000. [events/replay.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L89-L90) - **Owner identity:** Owner identifiers must be positive numbers, so requests without a valid owner are refused. [events/replay.py:91-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L91-L92) - **Validation gates:** A request or item must pass its validation check before it proceeds. [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612) - **Provider rules:** Items from an external provider must also pass that provider's own allowlist check. [documents/schemas.py:212-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L212-L232) - **Source versions:** An accepted source generation must be at least 1. [documents/schemas.py:468-468](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L468-L468) - **Reference formats:** Accession references must match the required format. [providers/filings.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/filings.py#L105-L106) - **Account contact:** An account email must be a valid email address. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) - **Actor limits:** An actor can be subject to a value limit. [providers/social_feeds.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/social_feeds.py#L195-L195) The supplied records cover only these validation rules, so they do not describe the feature's wider business purpose, its user-facing screens, or how it connects to collection, chat, or planning. [events/replay.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L89-L90) [events/replay.py:91-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L91-L92)

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|

## Rules

The business rules of this feature are listed in [Business Rules: General functions](fn-rules--cap-gen) [events/replay.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L89-L90) [events/replay.py:91-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L91-L92).

## Traceability

| Use case | Code |
|---|---|
