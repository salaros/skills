# ADR-0002: No `plugin.json` at the repo root

**Status:** Accepted
**Date:** 2026-12-21

## Context

Grok and Hermes read the open Agent Plugins format, a `plugin.json` at the package root. Copilot, Codex and Antigravity also read a root `plugin.json` when they find one, and it would shadow the manifest each of them is meant to read.

## Decision

The repo has no root `plugin.json`. `scripts/build-plugins.py` generates one from `.claude-plugin/plugin.json` inside the Grok and Hermes packages only.

## Consequences

Grok and Hermes cannot install straight from the repo; they need the built package. The four manifests in the repo stay the only ones to keep in step.
