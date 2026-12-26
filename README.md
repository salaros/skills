# Salaros AI skills

Small, self-contained agent skills, shipped as one plugin, `salaros-ai-skills`, that installs in Claude Code, GitHub Copilot, Codex, Antigravity, Gemini CLI, Grok Build and Hermes Agent.

## Skills

### User-invoked

You start these by typing the skill's name as a command, such as `/salaros-ai-skills:pdd`. The agent never starts one on its own.

| Skill | What it does |
|-------|--------------|
| [`pdd`](skills/pdd/SKILL.md) | Writes a Product Discovery Document: an opportunity assessment of whether an idea is worth pursuing, ending in a `Go`, `No-go` or `Parked` verdict before any BRD is written. |
| [`brd`](skills/brd/SKILL.md) | Writes a Business Requirements Document: why the business needs it, measurable success factors and business requirements, from a recorded stakeholder interview or a `Go` PDD. |
| [`trd`](skills/trd/SKILL.md) | Writes a Technical Requirements Document: non-functional requirements and constraints, each with a target, a measurement and a priority, walked through the ISO/IEC 25010 categories. |
| [`rfc`](skills/rfc/SKILL.md) | Writes a Request for Comments: criteria before options, each option at its strongest, a three-round debate between agents, and a Resolution the user decides. |
| [`spec`](skills/spec/SKILL.md) | Writes a technical design (SPEC): architecture, `D-n` design sections tracing back to the requirements, data model, interfaces, risks and test strategy. |

They form a chain, each building on the one before it. Start wherever your project is:

```text
discovery-interviews -> pdd -> brd -> trd -> rfc -> spec
```

### Model-invoked

The agent starts these itself when a task fits, and you can also type their names.

| Skill | What it does |
|-------|--------------|
| [`discovery-interviews`](skills/discovery-interviews/SKILL.md) | Records each user or stakeholder interview under `docs/research/interviews/`, then weighs several into a synthesis of themes, insights and recommendations under `docs/research/syntheses/` that a PDD can cite. |
| [`loose-ends`](skills/loose-ends/SKILL.md) | Keeps a `TODO.md` ledger at the repo root, in [todo-md](https://github.com/todo-md/todo-md) format, for open questions, unverified assumptions and deliberately deferred work. Needs no issue tracker. |
| [`pr-sweep`](skills/pr-sweep/SKILL.md) | Takes the open pull requests the user picks through to merged: updates each from its base, reviews it on Spec, Correctness and Standards, fixes findings and unresolved comments, waits for checks and merges. Needs the GitHub CLI (`gh`). |
| [`resolving-merge-conflicts`](skills/resolving-merge-conflicts/SKILL.md) | Resolves a stopped merge, rebase or cherry-pick hunk by hunk from why each side made its change, runs the repo's checks and finishes the operation. |
| [`council`](skills/council/SKILL.md) | Puts a decision with several credible paths to three independent voices, one of them always a Dissenter, has a fourth review their answers blind, and gives a verdict with the strongest dissent, a tripwire and one first step. On request, seats run on other providers' models. |
| [`wsl-bash`](skills/wsl-bash/SKILL.md) | Runs shell work through WSL2 Bash and Linux tools rather than cmd.exe or PowerShell. |
| [`edge-browser`](skills/edge-browser/SKILL.md) | Uses Microsoft Edge (via the Claude extension) as the browser. |

## License

[MIT](LICENSE)
