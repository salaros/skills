# ADR-0003: Claude's plugin directory reads a built branch

**Status:** Accepted
**Date:** 2026-12-21

## Context

Claude's plugin directory refuses a submission that holds scripts, package-manager commands or a `CLAUDE.md`, unless the organization is Verified. This repo needs its scripts, its eval fixtures and its agent instructions.

## Decision

CI builds the Claude package and commits it to the `claude-directory` branch whenever the version rises, then tags the commit on `development` and creates the GitHub release. The directory is pointed at that branch. Nobody edits the branch by hand.

## Consequences

`skills/` may hold only Markdown and each skill's `agents/openai.yaml`, which the build leaves out of the Claude package. The packaged README is cut to its intro, Skills and License. A release reaches the directory only through a version bump.
