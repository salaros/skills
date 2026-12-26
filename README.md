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

## Install

Pick one route per agent: installing both a plugin and skills.sh copies gives you every skill twice.

**Claude Code**

```bash
claude plugin marketplace add salaros/skills
claude plugin install salaros-ai-skills@salaros
```

**GitHub Copilot CLI**

```bash
copilot plugin marketplace add salaros/skills
copilot plugin install salaros-ai-skills@salaros
```

In VS Code, run **Chat: Install Plugin From Source** and enter `https://github.com/salaros/skills`.

**Codex**

```bash
codex plugin marketplace add salaros/skills
codex plugin add salaros-ai-skills@salaros
```

**Antigravity**

```bash
agy plugin install https://github.com/salaros/skills
```

**Gemini CLI**

```bash
gemini extensions install https://github.com/salaros/skills
```

**OpenAI plugin directory, Grok Build, Hermes Agent**: use the [built packages](#build-packages).

**Any other agent** (editable copies, updated by hand)

```bash
npx skills@latest add salaros/skills
```

## Build packages

```bash
uv run scripts/build-plugins.py
```

This writes a folder, `dist/<platform>/salaros-ai-skills/`, and a ZIP, `dist/salaros-ai-skills-<version>-<platform>.zip`, for each platform:

| Platform | Manifest | How to use it |
|----------|----------|---------------|
| `claude` | `.claude-plugin/plugin.json` | `claude --plugin-dir dist/claude/salaros-ai-skills` |
| `openai` | `.codex-plugin/plugin.json` | Upload the ZIP at [platform.openai.com/plugins](https://platform.openai.com/plugins) |
| `copilot` | `.claude-plugin/plugin.json` | `copilot plugin install ./dist/copilot/salaros-ai-skills` |
| `gemini-antigravity` | `gemini-extension.json`, `.antigravity-plugin/plugin.json` | `agy plugin install ./dist/gemini-antigravity/salaros-ai-skills`, or `gemini extensions install` with the same path |
| `grok` | `plugin.json` ([Agent Plugins](https://agent-plugins.org/)) | `grok plugin install ./dist/grok/salaros-ai-skills --trust` |
| `hermes` | `plugin.json` ([Agent Plugins](https://agent-plugins.org/)) | Copy the folder into `~/.hermes/plugins/`, then `hermes plugins enable salaros-ai-skills` |

Hermes does not list plugin skills to the agent: ask for one by name, such as `salaros-ai-skills:pdd`. The `grok` package suits any other agent that reads Agent Plugins.

Files sit at the root of each ZIP. GitHub's **Download ZIP** adds a wrapping folder, so do not upload that one.

### Claude plugin directory

The directory refuses scripts, so it cannot take this repo as it is. On each push to `development` that raises the version, CI commits the `claude` package to the `claude-directory` branch, tags the commit and creates a GitHub release with the ZIPs. In the [developer portal](https://claude.ai/directory/manage), submit this repo with **Branch or tag** set to `claude-directory` and **Plugin path** left empty. Never edit that branch by hand.

## Layout

```text
.claude-plugin/plugin.json       # source of truth: Claude Code, Copilot
.claude-plugin/marketplace.json  # makes the repo its own marketplace
.claude-plugin/icon.png          # copy of assets/icon.png, where Claude's plugin directory wants it
.codex-plugin/plugin.json        # OpenAI: Codex, ChatGPT
.antigravity-plugin/plugin.json  # Antigravity
gemini-extension.json            # Gemini CLI
assets/icon.png                  # plugin icon, full bleed
assets/icon-padded.png           # same icon with ~10% transparent margin, for Antigravity
scripts/build-plugins.py         # builds dist/: a folder and a ZIP per platform
skills/<name>/SKILL.md           # one folder per skill, one level deep
skills/<name>/*TEMPLATE.md       # document templates, read only when a document is written
skills/<name>/agents/openai.yaml # Codex's name, summary and invocation policy for the skill
AGENTS.md                        # rules for agents working in this repo; .claude/CLAUDE.md imports it
CHANGELOG.md                     # what changed in each release
docs/adr/                        # decision records: why the repo's rules are what they are
scripts/bump-version.py          # writes a new version to every manifest and dates the changelog
evals/<skill>/<case>/case.yaml   # tests: what each skill must do with a given prompt
```

Skills stay one level deep under `skills/`: Antigravity and Gemini CLI do not scan nested folders.

## Contributing

- Each skill must stand on its own: never reference or defer to another skill, since the reader may not have it installed.
- If a skill depends on a tool (an MCP server, a CLI), name the tool and say what to do when it is absent.
- Quote any frontmatter value that contains `: `.
- Keep `skills/` free of anything but Markdown and each skill's `agents/openai.yaml`: Claude's plugin directory refuses scripts.
- A skill only a person should start sets `disable-model-invocation: true` in `SKILL.md` and `policy.allow_implicit_invocation: false` in `agents/openai.yaml`. Every skill's `description` says when the agent should reach for it, because some harnesses honour neither switch.
- Change `name` in `.claude-plugin/plugin.json` and the other manifests together.
- To release, write the entries under `## Unreleased` in `CHANGELOG.md`, run `uv run scripts/bump-version.py patch` (or `minor`, `major`, or a version) and commit. CI does the rest.
- After changing a skill or a manifest, run:

  ```bash
  uv run scripts/check-frontmatter.py
  uv run scripts/check-manifests.py
  uv run scripts/check-shared-sections.py
  uv run scripts/check-evals.py
  uv run scripts/build-plugins.py
  claude plugin validate . --strict
  claude plugin validate dist/claude/salaros-ai-skills --strict --profile directory
  ```

## Testing

The cases in `evals/` run a real Claude session against each skill and grade what it did. They need a signed-in Claude Code (`claude auth login`) and count towards your usage, so CI only checks that the suite is complete (`check-evals.py`).

One case per skill, one run each:

```bash
claude plugin eval . --tag smoke --runs 1 --ablation none --scaffold --allow-tools Write Edit --no-publish
```

- `--tag <skill>` runs one skill's cases; leave `--tag` out for all of them.
- Leave out `--runs 1` for three runs per case, which shows how steady a result is.
- Leave out `--ablation none` to run each case without the plugin too, which shows what the skill adds.
- `--scaffold` runs the cases' `fixture.sh` scripts, and `--allow-tools Write Edit` lets Claude write files in the throwaway workspace. Without either, most cases fail.

- `--case <name>` runs one case by the `name:` in its `case.yaml`. It takes one name, or a `*` glob such as `'wsl-bash-*'`; a second `--case` or a `[ab]` bracket matches nothing.
- A case takes three to six minutes. Add `-j 4` to run four at once, and start anything longer than one case in the background.

Results land in `evals/results/`, which git ignores. They hold scores, not answers: to see the answer a failed grader read, run `uv run scripts/eval-answer.py <case name>`.

Run a new case once without `--ablation none`. A case that also passes without the plugin tests Claude, not the skill.

## License

[MIT](LICENSE)
