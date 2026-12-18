# Salaros AI skills

Small, self-contained agent skills, shipped as one plugin, `salaros-ai-skills`, that installs in Claude Code, GitHub Copilot, Codex, Antigravity, Gemini CLI, Grok Build and Hermes Agent.

## Skills

| Skill | What it does |
|-------|--------------|
| [`loose-ends`](skills/loose-ends/SKILL.md) | Keeps a `TODO.md` ledger at the repo root, in [todo-md](https://github.com/todo-md/todo-md) format, for open questions, unverified assumptions and deliberately deferred work. Needs no issue tracker. |
| [`pdd`](skills/pdd/SKILL.md) | Writes a Product Discovery Document: an opportunity assessment of whether an idea is worth pursuing, ending in a `Go`, `No-go` or `Parked` verdict before any BRD is written. |
| [`brd`](skills/brd/SKILL.md) | Writes a Business Requirements Document: why the business needs it, measurable success factors and business requirements, from a recorded stakeholder interview or a `Go` PDD. |
| [`trd`](skills/trd/SKILL.md) | Writes a Technical Requirements Document: non-functional requirements and constraints, each with a target, a measurement and a priority, walked through the ISO/IEC 25010 categories. |
| [`rfc`](skills/rfc/SKILL.md) | Writes a Request for Comments: criteria before options, each option at its strongest, a three-round debate between agents, and a Resolution the user decides. |
| [`spec`](skills/spec/SKILL.md) | Writes a technical design (SPEC): architecture, `D-n` design sections tracing back to the requirements, data model, interfaces, risks and test strategy. |
| [`discovery-interviews`](skills/discovery-interviews/SKILL.md) | Records each user or stakeholder interview under `docs/research/interviews/`, then weighs several into a synthesis of themes, insights and recommendations under `docs/research/syntheses/` that a PDD can cite. |
| [`pr-sweep`](skills/pr-sweep/SKILL.md) | Takes the open pull requests the user picks through to merged: updates each from its base, reviews it on Spec and Standards, fixes findings and unresolved comments, waits for checks and merges. Needs the GitHub CLI (`gh`). |
| [`resolving-merge-conflicts`](skills/resolving-merge-conflicts/SKILL.md) | Resolves a stopped merge, rebase or cherry-pick hunk by hunk from why each side made its change, runs the repo's checks and finishes the operation. |
| [`wsl-bash`](skills/wsl-bash/SKILL.md) | Runs shell work through WSL2 Bash and Linux tools rather than cmd.exe or PowerShell. |
| [`edge-browser`](skills/edge-browser/SKILL.md) | Uses Microsoft Edge (via the Claude extension) as the browser. |

## License

[MIT](LICENSE)
