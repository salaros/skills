# ADR-0001: Skills sit one level deep

**Status:** Accepted
**Date:** 2026-12-21

## Context

Grouping skills into folders such as `skills/documents/` would make the collection easier to browse. Antigravity and Gemini CLI find a skill only at `skills/<name>/SKILL.md` and do not scan nested folders.

## Decision

Every skill lives at `skills/<name>/SKILL.md`. Grouping is done in the README, by who invokes each skill.

## Consequences

A grouped layout would silently drop skills on two platforms. Skill names must be unique across the whole collection.
