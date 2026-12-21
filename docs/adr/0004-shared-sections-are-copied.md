# ADR-0004: A section several skills share is copied, not referenced

**Status:** Accepted
**Date:** 2026-12-21

## Context

The document skills share a method word for word (`## Interviewing`). One shared skill that the others load would remove the duplication, but a skill installed alone, as skills.sh allows, would then point at a skill the reader does not have.

## Decision

Each skill stands on its own and never refers to another. A shared section is copied into every skill that needs it, and `scripts/check-shared-sections.py` fails when the copies drift.

## Consequences

An edit to a shared section is made in every copy. The cost is a few hundred repeated words per skill.
