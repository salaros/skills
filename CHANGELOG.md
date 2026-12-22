# Changelog

What changed in each release of `salaros-ai-skills`. Releases before 2.5.0 are in the git history.

## Unreleased

- `pr-sweep` reviews on a third axis, Correctness: it reads every hunk, removed line and changed function's callers for defects, and checks the pull request's own claims about behaviour.
- `pr-sweep` takes `--repo owner/name` to sweep another repository's pull requests, and its refusals name the repository the arguments were checked against.
- `pr-sweep` no longer asks about a merge permission rule before the sweep: it runs the merge and offers the rule only if the harness refuses it.

## 2.5.1 - 2026-12-21

- The document skills and `discovery-interviews` keep their templates in files beside `SKILL.md`, read only when a document is written.

## 2.5.0 - 2026-12-20

- `brd`, `pdd`, `rfc`, `spec` and `trd` are now user-invoked in Codex as well as in Claude Code: the agent no longer starts them on its own.
- Every skill has a display name and a short description in Codex's skill picker.
