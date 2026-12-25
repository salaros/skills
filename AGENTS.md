# Salaros AI skills

This repo is one plugin, `salaros-ai-skills` (display name "Salaros AI skills"). Each skill lives in `skills/<name>/SKILL.md`, exactly one level deep; never group skills into subfolders (ADR-0001).

The reason behind a rule marked (ADR-n) is in `docs/adr/`. Read the record before you change or bend its rule.

## Manifests

- `.claude-plugin/plugin.json` is the source of truth. Claude Code and GitHub Copilot read it.
- `.claude-plugin/marketplace.json` lists that one plugin (source `./`) so the repo is its own marketplace. Never add a `version` to its entry, where it would drift.
- `.codex-plugin/plugin.json` (OpenAI: Codex and ChatGPT), `.antigravity-plugin/plugin.json` (Antigravity) and `gemini-extension.json` (Gemini CLI) mirror its `name` and `version`. `scripts/bump-version.py` writes the version to all four; never edit it by hand.
- OpenAI's plugin upload requires `.codex-plugin/plugin.json`: do not rely on it reading the Claude manifest. `interface.displayName` and `interface.shortDescription` are limited to 30 characters, `interface.defaultPrompt` to three prompts (so is Antigravity's `suggestedPrompts`).
- Never add a root `plugin.json` (ADR-0002). `scripts/build-plugins.py` generates one inside the Grok and Hermes packages only.
- `scripts/build-plugins.py` writes a folder and a ZIP per platform to `dist/` (ignored by git). To add a platform, add a line to its `PLATFORMS` and a row to the README table.
- Claude's plugin directory follows the `claude-directory` branch (ADR-0003), where CI commits `dist/claude/` whenever the version rises, then tags the commit and creates the GitHub release. Never edit that branch by hand. Keep `skills/` free of anything but Markdown and each skill's `agents/openai.yaml`, which the build puts in the OpenAI package only.
- A release reaches an installed copy only through the marketplace it was installed from. A marketplace that vendors this plugin copies it from `claude-directory`. When the `MARKETPLACE_SYNC_REPO` and `MARKETPLACE_SYNC_TOKEN` secrets are set, the release job starts that repository's `sync-upstream.yml` workflow; its pull request still has to be merged there.
- To release, write the entries under `## Unreleased` in `CHANGELOG.md`, then run `uv run scripts/bump-version.py patch` (or `minor`, `major`, or a version).

## Writing skills

- Each skill must stand on its own. Never reference, defer to, or tell Claude to load another skill (ADR-0004).
- If a skill depends on a tool (an MCP server, a CLI), name the tool and say what to do when it is absent.
- A skill is user-invoked (only a person starts it) or model-invoked. User-invoked means `disable-model-invocation: true` in `SKILL.md` and `policy.allow_implicit_invocation: false` in its `agents/openai.yaml`, both or neither. Every skill's `description` carries the cases that should trigger it, a user-invoked one's too (ADR-0005). The README lists each skill under its group.
- Every skill has an `agents/openai.yaml` with `interface.display_name` and `interface.short_description`, for Codex's skill picker.
- A document skill keeps each template in a Markdown file beside its `SKILL.md`, which links to it, so the template loads only when a document is written. `scripts/check-frontmatter.py` fails on a link to a missing file.
- Frontmatter `name` must match the skill's folder. Quote a frontmatter value that contains `: ` or starts with a YAML indicator character: Claude Code tolerates it unquoted; stricter installers skip the skill.
- A section several skills share word for word (`## Interviewing` in the document skills) is copied, not referenced (ADR-0004), so edit every copy together. `scripts/check-shared-sections.py` lists the shared headings and fails on drift.
- After changing a skill or a manifest, run all seven (CI runs the first five):
  - `uv run scripts/check-frontmatter.py`
  - `uv run scripts/check-manifests.py`
  - `uv run scripts/check-shared-sections.py`
  - `uv run scripts/check-evals.py`
  - `uv run scripts/build-plugins.py`
  - `claude plugin validate . --strict`
  - `claude plugin validate dist/claude/salaros-ai-skills --strict --profile directory`

## Testing skills

- Each skill has eval cases in `evals/<skill>/<case>/case.yaml`, run by `claude plugin eval` (commands in the README). When a skill's behaviour changes, change or add its case, and run that skill's cases.
- A pull request that changes a `SKILL.md` and nothing under that skill's `evals/` folder fails CI (`scripts/check-skill-evals.py`), unless its description carries the line `Evals: none needed`.
- Run a new case once with the ablation (leave out `--ablation none`). A case that passes without the plugin is reworded until it fails there, or dropped.
- When a regex grader fails, read the answer before changing the grader: `uv run scripts/eval-answer.py <case name>`.
- Every skill keeps one case tagged `smoke`. A case that needs files gets a `fixture.sh` beside it.
- Grant no shell (Bash, PowerShell) in a case: evals refuse it on native Windows. Prefer regex, `tool_used` and `file_exists` graders, which are free, over `llm`.
