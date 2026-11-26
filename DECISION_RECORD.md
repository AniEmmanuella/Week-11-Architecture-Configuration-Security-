# Architecture decision record

## Decision
Use a route → service → repository structure, with environment-based configuration.

## Context
A single module that mixes HTTP handling, business rules and SQL becomes difficult to test and change safely.

## Options considered
1. Keep all logic in route handlers.
2. Separate service and repository layers.

## Chosen option
Option 2. It makes business rules testable without HTTP and keeps SQL out of the API layer.

## Consequences
- More files and a small amount of additional structure.
- Unit tests can target the service directly.
- Database implementation can be replaced with less impact on routes.
- Secrets must be supplied through the environment at runtime.
