# Architecture

## Purpose and Scope

- [Architecture](architecture): Describes the modular style: each feature has a web UI module with a client API wrapper and barrel exports, and a backend module with a facade or service layer, REST routes, Pydantic DTOs, and registration metadata. Shared authentication sits in a separate core package.