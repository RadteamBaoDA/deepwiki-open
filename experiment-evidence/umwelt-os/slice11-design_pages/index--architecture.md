# Architecture

## Purpose and Scope

- [Architecture](architecture): Describes the modular structure: a core platform layer (core/auth) and feature modules (modules/goals, modules/tasks) that each expose a facade, REST routes under /api/v1, agent tools, and registration metadata, with matching web UI modules under apps/web/modules.