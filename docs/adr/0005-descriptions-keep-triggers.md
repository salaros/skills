# ADR-0005: Every skill's description keeps its triggers

**Status:** Accepted
**Date:** 2026-12-21

## Context

A user-invoked skill sets `disable-model-invocation: true` (Claude Code) and `policy.allow_implicit_invocation: false` (Codex), so on those two the model never reads its description, and a one-line summary for a person would do. Version 2.5.0 briefly shipped such summaries. Whether Gemini CLI, Antigravity, Copilot, Grok and Hermes honour either switch is unconfirmed, and there the description is all an agent has to decide when to load the skill.

## Decision

Every skill's `description` carries the cases that should trigger it, a user-invoked one's too. The short, person-facing text lives in `agents/openai.yaml`.

## Consequences

Descriptions of user-invoked skills are longer than a person browsing commands needs. Revisit if every supported harness is shown to honour an invocation switch.
